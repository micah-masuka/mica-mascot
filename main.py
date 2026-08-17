"""Mica: a tiny Tamagotchi-style cat that runs in the browser with Pyodide."""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass
from random import choice

from js import document, localStorage, setInterval
from pyodide.ffi import create_proxy


SAVE_KEY = "mica-python-pet-v1"


@dataclass
class PetState:
    fullness: int = 72
    happiness: int = 78
    energy: int = 68
    last_update: float = 0.0

    def clamp(self) -> None:
        self.fullness = max(0, min(100, self.fullness))
        self.happiness = max(0, min(100, self.happiness))
        self.energy = max(0, min(100, self.energy))

    def apply_elapsed_time(self) -> None:
        now = time.time()
        if self.last_update:
            minutes = min((now - self.last_update) / 60, 8 * 60)
            self.fullness -= int(minutes / 4)
            self.happiness -= int(minutes / 6)
            self.energy -= int(minutes / 8)
        self.last_update = now
        self.clamp()

    @property
    def mood(self) -> str:
        if self.energy < 25:
            return "sleepy"
        if self.fullness < 25:
            return "hungry"
        if self.happiness < 25:
            return "lonely"
        if min(self.fullness, self.happiness, self.energy) > 78:
            return "delighted"
        return "content"


def load_state() -> PetState:
    raw = localStorage.getItem(SAVE_KEY)
    if raw:
        try:
            saved = json.loads(str(raw))
            state = PetState(**{key: saved[key] for key in asdict(PetState()) if key in saved})
            state.apply_elapsed_time()
            return state
        except (ValueError, TypeError, KeyError):
            pass
    state = PetState(last_update=time.time())
    return state


pet = load_state()

MOOD_MESSAGES = {
    "sleepy": "Mica is blinking slowly. A nap would be lovely.",
    "hungry": "Mica is politely staring at the snack cupboard.",
    "lonely": "Mica misses you. A little attention would help.",
    "delighted": "Mica is thriving — purr engine fully activated!",
    "content": "Mica is comfortable and curious.",
}

REACTIONS = {
    "play": ("Zoomies achieved!", "🧶", {"fullness": -5, "happiness": 20, "energy": -10}),
    "rest": ("A very strategic catnap.", "💤", {"fullness": -3, "happiness": 2, "energy": 26}),
    "pet": ("Purrrrr…", "💜", {"fullness": 0, "happiness": 12, "energy": 1}),
}

FOODS = {
    "fish": ("Mrrp! Fish is Mica's favourite.", "🐟", {"fullness": 22, "happiness": 3, "energy": 1}),
    "chicken": ("A proper little feast!", "🍗", {"fullness": 16, "happiness": 3, "energy": 4}),
    "milk": ("A cosy milk break.", "🥛", {"fullness": 9, "happiness": 8, "energy": 2}),
}


def element(selector: str):
    return document.querySelector(selector)


def save() -> None:
    pet.last_update = time.time()
    localStorage.setItem(SAVE_KEY, json.dumps(asdict(pet)))


def render(message: str | None = None, reaction: str = "") -> None:
    values = {
        "hunger": pet.fullness,
        "happy": pet.happiness,
        "energy": pet.energy,
    }
    for name, value in values.items():
        element(f"#{name}").value = value
        element(f"#{name}-value").textContent = f"{value}%"

    mood = pet.mood
    element("#scene").dataset.mood = mood
    element("#pet-status").textContent = message or MOOD_MESSAGES[mood]
    element("#reaction").textContent = reaction


def apply_changes(message: str, reaction: str, changes: dict[str, int]) -> None:
    for stat, amount in changes.items():
        setattr(pet, stat, getattr(pet, stat) + amount)
    pet.clamp()
    save()
    render(message, reaction)


def handle_click(event) -> None:
    action = str(event.currentTarget.dataset.action)
    if action == "feed":
        tray = element("#food-tray")
        is_open = bool(tray.hidden)
        tray.hidden = not is_open
        event.currentTarget.setAttribute("aria-expanded", str(is_open).lower())
        if is_open:
            element("#pet-status").textContent = "What should Mica have?"
        return
    apply_changes(*REACTIONS[action])


def handle_food(event) -> None:
    food = str(event.currentTarget.dataset.food)
    apply_changes(*FOODS[food])
    element("#food-tray").hidden = True
    element('[data-action="feed"]').setAttribute("aria-expanded", "false")


def tick() -> None:
    pet.fullness -= 1
    if pet.fullness < 35:
        pet.happiness -= 1
    if pet.energy < 30:
        pet.happiness -= 1
    pet.clamp()
    save()
    render()


_proxies = []
for button in document.querySelectorAll("[data-action]"):
    proxy = create_proxy(handle_click)
    _proxies.append(proxy)
    button.addEventListener("click", proxy)
    button.disabled = False

for button in document.querySelectorAll("[data-food]"):
    proxy = create_proxy(handle_food)
    _proxies.append(proxy)
    button.addEventListener("click", proxy)
    button.disabled = False

_tick_proxy = create_proxy(tick)
_proxies.append(_tick_proxy)
setInterval(_tick_proxy, 60_000)

render(choice(("Mica woke up!", "Mica is ready for company.", "A curious cat appears.")))
