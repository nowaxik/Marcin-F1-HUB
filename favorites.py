"""Read and write two preference IDs in the current browser."""
import streamlit as st

from weekend import identifier

STORE_SCRIPT = '''
        const key = "marcin-f1-hub:favorites:v1" + window.location.pathname;
        export default function ({data, setStateValue}) {
            let saved = data.pending;
            try {
                if (saved) localStorage.setItem(key, JSON.stringify(saved));
                else saved = JSON.parse(localStorage.getItem(key) || "null");
            } catch (_) {
                // Session State continues to hold the preference if storage is unavailable.
                saved ||= data.known;
            }
            const value = {
                driver: typeof saved?.driver === "string" ? saved.driver : "",
                team: typeof saved?.team === "string" ? saved.team : ""
            };
            if (!data.known || value.driver !== data.known.driver || value.team !== data.known.team) {
                setStateValue("saved", value);
            }
        }
    '''


def browser_favorites():
    browser_store = st.components.v2.component(
        "f1_hub_preferences", js=STORE_SCRIPT,
        html='<span style="display:none" aria-hidden="true"></span>',
    )
    state = st.session_state.get("favorite_storage", {})
    known = state.get("saved") if state else None
    pending = st.session_state.get("favorite_update")
    if pending and pending == known:
        st.session_state.pop("favorite_update")
        pending = None
    mounted = browser_store(key="favorite_storage", on_saved_change=lambda: None,
                            data={"pending": pending, "known": known})
    saved = pending or mounted.get("saved") or {}
    if not isinstance(saved, dict):
        saved = {}
    return {key: identifier(saved.get(key)) for key in ("driver", "team")}


def _name_key(name):
    return "".join(char for char in str(name or "").casefold() if char.isalnum())


TEAM_ALIASES = {
    "aston_martin": ("Aston Martin",), "haas": ("Haas F1 Team", "Haas"),
    "rb": ("RB", "Racing Bulls"), "racing_bulls": ("RB", "Racing Bulls"), "toro_rosso": ("Toro Rosso",),
    "alphatauri": ("AlphaTauri",), "red_bull": ("Red Bull", "Red Bull Racing"),
    "sauber": ("Kick Sauber", "Sauber"), "alfa": ("Alfa Romeo",),
}


def favorite_marks(row, preferences, drivers=(), teams=()):
    marks = []
    driver_id = preferences["driver"]
    team_id = preferences["team"]
    if driver_id:
        chosen = next((d for d in drivers if d.get("driverId") == driver_id), {})
        code = str(chosen.get("code") or "").upper()
        if row.get("driver_id") == driver_id or (not row.get("driver_id") and code and
                                                 str(row.get("driver_code") or "").upper() == code):
            marks.append("Ulubiony kierowca")
    if team_id:
        chosen = next((t for t in teams if t.get("constructorId") == team_id), {})
        names = {_name_key(name) for name in (*TEAM_ALIASES.get(team_id, ()), team_id, chosen.get("name"))}
        names.discard("")
        if row.get("team_id") == team_id or (not row.get("team_id") and _name_key(row.get("team")) in names):
            marks.append("Ulubiony zespół")
    return marks
