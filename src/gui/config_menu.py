import tkinter as tk
from tkinter import messagebox

from ..physics.simulation_config import SimulationConfig
from ..physics.unit_conversion import mass_to_real, velocity_to_real


class ConfigMenu:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("SpaceFlight Simulation")
        self.root.resizable(False, False)

        self.config: SimulationConfig | None = None
        self.num_bodies = tk.IntVar(value=3)

        defaults = SimulationConfig()
        moon_mass_default = (
            f"{mass_to_real(defaults.moon_mass):.4e}"
            if defaults.moon_mass is not None
            else ""
        )
        moon_vx_default = (
            f"{abs(velocity_to_real(defaults.moon_vx)):.3f}"
            if defaults.moon_vx is not None
            else ""
        )

        tk.Radiobutton(
            self.root,
            text="2 Bodies",
            variable=self.num_bodies,
            value=2,
            command=self._toggle_moon,
        ).grid(row=0, column=0, padx=8, pady=6)

        tk.Radiobutton(
            self.root,
            text="3 Bodies",
            variable=self.num_bodies,
            value=3,
            command=self._toggle_moon,
        ).grid(row=0, column=1, padx=8, pady=6)

        self.earth_mass = self._add_field(
            1, "Earth Mass (kg):", f"{mass_to_real(defaults.earth_mass):.4e}"
        )
        self.rocket_mass = self._add_field(
            2, "Rocket Mass (kg):", f"{mass_to_real(defaults.rocket_mass):.4e}"
        )
        self.rocket_vx = self._add_field(
            3, "Rocket Velocity (km/s):", f"{velocity_to_real(defaults.rocket_vx):.3f}"
        )
        self.moon_mass = self._add_field(4, "Moon Mass (kg):", moon_mass_default)
        self.moon_vx = self._add_field(5, "Moon Velocity (km/s):", moon_vx_default)

        tk.Button(self.root, text="Start", command=self._start).grid(
            row=6, column=0, columnspan=2, pady=10
        )

    def _add_field(self, row: int, label: str, default: str) -> tk.Entry:
        tk.Label(self.root, text=label).grid(
            row=row, column=0, sticky="w", padx=8, pady=4
        )
        entry = tk.Entry(self.root)
        entry.insert(0, default)
        entry.grid(row=row, column=1, padx=8, pady=4)
        return entry

    def _toggle_moon(self) -> None:
        state = "normal" if self.num_bodies.get() == 3 else "disabled"
        self.moon_mass.config(state=state)
        self.moon_vx.config(state=state)

    def _start(self) -> None:
        try:
            num_bodies = self.num_bodies.get()
            earth_mass = float(self.earth_mass.get())
            rocket_mass = float(self.rocket_mass.get())
            rocket_vx = float(self.rocket_vx.get())
            moon_mass = float(self.moon_mass.get()) if num_bodies == 3 else None
            moon_vx = - float(self.moon_vx.get()) if num_bodies == 3 else None

            self.config = SimulationConfig(
                num_bodies=num_bodies,
                earth_mass=earth_mass,
                rocket_mass=rocket_mass,
                rocket_vx=rocket_vx,
                moon_mass=moon_mass,
                moon_vx=moon_vx,
            )
        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return

        self.root.destroy()

    def run(self) -> SimulationConfig | None:
        self.root.mainloop()
        return self.config
