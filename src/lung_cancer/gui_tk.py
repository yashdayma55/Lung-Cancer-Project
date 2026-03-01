from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox

from lung_cancer.data import get_age_bounds
from lung_cancer.predict import predict


FEATURES = [
    "GENDER",
    "AGE",
    "SMOKING",
    "YELLOW_FINGERS",
    "ANXIETY",
    "PEER_PRESSURE",
    "CHRONIC_DISEASE",
    "FATIGUE",
    "ALLERGY",
    "WHEEZING",
    "ALCOHOL_CONSUMING",
    "COUGHING",
    "SHORTNESS_OF_BREATH",
    "SWALLOWING_DIFFICULTY",
    "CHEST_PAIN",
]


YES_NO_OPTIONS = ["1 (No)", "2 (Yes)"]


class LungCancerApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Lung Cancer Risk Predictor")
        self.geometry("600x650")
        self.resizable(False, False)

        self.min_age, self.max_age = get_age_bounds()

        self.inputs: dict[str, tk.Variable] = {}
        self._build_form()

    def _build_form(self) -> None:
        heading = ttk.Label(self, text="Lung Cancer Risk Predictor", font=("Segoe UI", 16))
        heading.pack(pady=12)

        info = ttk.Label(
            self,
            text=f"Enter values. Age must be {self.min_age} - {self.max_age}.",
        )
        info.pack(pady=6)

        form_frame = ttk.Frame(self)
        form_frame.pack(padx=20, pady=10, fill="x")

        self._add_select(form_frame, "GENDER", ["M", "F"])
        self._add_entry(form_frame, "AGE")

        for feature in FEATURES:
            if feature in {"GENDER", "AGE"}:
                continue
            self._add_select(form_frame, feature, YES_NO_OPTIONS)

        button_frame = ttk.Frame(self)
        button_frame.pack(pady=12)

        submit_btn = ttk.Button(button_frame, text="Predict", command=self._on_submit)
        submit_btn.pack(side="left", padx=5)

        clear_btn = ttk.Button(button_frame, text="Clear", command=self._on_clear)
        clear_btn.pack(side="left", padx=5)

        self.result_label = ttk.Label(self, text="", font=("Segoe UI", 12))
        self.result_label.pack(pady=10)

    def _add_entry(self, parent: ttk.Frame, field: str) -> None:
        label = ttk.Label(parent, text=field.replace("_", " ").title())
        label.pack(anchor="w")
        var = tk.StringVar()
        entry = ttk.Entry(parent, textvariable=var)
        entry.pack(fill="x", pady=4)
        self.inputs[field] = var

    def _add_select(self, parent: ttk.Frame, field: str, options: list[str]) -> None:
        label = ttk.Label(parent, text=field.replace("_", " ").title())
        label.pack(anchor="w")
        var = tk.StringVar()
        combo = ttk.Combobox(parent, textvariable=var, values=options, state="readonly")
        combo.pack(fill="x", pady=4)
        self.inputs[field] = var

    def _parse_yes_no(self, value: str) -> int:
        if not value:
            raise ValueError("Missing yes/no value.")
        return int(value.split()[0])

    def _validate(self) -> dict[str, object]:
        data: dict[str, object] = {}

        gender = self.inputs["GENDER"].get().strip()
        if gender not in {"M", "F"}:
            raise ValueError("Gender must be M or F.")
        data["GENDER"] = gender

        age_str = self.inputs["AGE"].get().strip()
        if not age_str.isdigit():
            raise ValueError("Age must be a number.")
        age = int(age_str)
        if not (self.min_age <= age <= self.max_age):
            raise ValueError(f"Age must be between {self.min_age} and {self.max_age}.")
        data["AGE"] = age

        for feature in FEATURES:
            if feature in {"GENDER", "AGE"}:
                continue
            data[feature] = self._parse_yes_no(self.inputs[feature].get())

        return data

    def _on_submit(self) -> None:
        try:
            payload = self._validate()
            result = predict(payload)
            label = "Risk of lung cancer" if result["label"] == 1 else "Low risk"
            percent = f"{result['probability'] * 100:.1f}%"
            self.result_label.config(text=f"{label} (probability: {percent})")
        except Exception as exc:  # pylint: disable=broad-except
            messagebox.showerror("Validation Error", str(exc))

    def _on_clear(self) -> None:
        for var in self.inputs.values():
            var.set("")
        self.result_label.config(text="")


def main() -> None:
    app = LungCancerApp()
    app.mainloop()


if __name__ == "__main__":
    main()
