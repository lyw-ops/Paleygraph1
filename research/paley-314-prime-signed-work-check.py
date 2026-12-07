"""Binary64 checks for the R314 terminal-mask signed-work identities."""

import json
import sys
from math import sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft

ROOT = Path(__file__).resolve().parents[1]
CONTROL = run_path(str(ROOT / "coordination/drafts/round-296-square-order-control-check.py"))


def measure(kind, base):
    symbol = CONTROL[kind + "_symbol"](base)
    n = len(symbol)
    T = CONTROL["window"](n)
    b = 4 * T
    normalization = sqrt(T)
    kernel = irfft(symbol[: n // 2 + 1], n=n)[1:]

    def orbit():
        state = np.zeros(n)
        for _ in range(b):
            activation = np.abs(state)
            activation[0] = np.hypot(2.0, state[0])
            incoming = irfft(rfft(activation) * symbol[: n // 2 + 1], n=n)
            nxt = (state + incoming) / 2
            yield state, activation, incoming, nxt
            state = nxt

    for _, _, _, endpoint in orbit():
        pass
    masks = {side: side * endpoint[1:] < 0 for side in (1, -1)}
    rows = {
        side: dict.fromkeys(
            ("fixed_work", "fixed_movement", "moving_work", "moving_loss",
             "root_work", "root_static", "root_source_velocity_abs",
             "root_receiver_velocity_abs", "root_receiver_velocity_signed",
             "mean_charge"), 0.0
        )
        for side in masks
    }
    for state, activation, incoming, nxt in orbit():
        for side, mask in masks.items():
            row = rows[side]
            previous = side * state[1:]
            field = side * incoming[1:]
            new = side * nxt[1:]
            prior_negative = np.maximum(-previous, 0.0)
            new_negative = np.maximum(-new, 0.0)
            row["fixed_work"] += np.dot(new[mask], (field - previous)[mask])
            movement = new[mask] - previous[mask]
            row["fixed_movement"] += np.dot(movement, movement)
            row["moving_work"] += np.dot(new_negative, previous - field)
            negative_change = new_negative - prior_negative
            row["moving_loss"] += np.dot(negative_change, negative_change)
            row["moving_loss"] += 2 * np.dot(new_negative, np.maximum(previous, 0.0))
            kernel_side = side * kernel[mask]
            root_activation = activation[0]
            old_pairing = np.dot(kernel_side, previous[mask])
            incoming_pairing = np.dot(kernel_side, field[mask])
            activation_pairing = np.dot(kernel_side, activation[1:][mask])
            root_source_velocity = root_activation * (incoming_pairing - old_pairing)
            root_receiver_velocity = side * (incoming[0] - state[0]) * activation_pairing
            row["root_work"] += root_activation * incoming_pairing - side * incoming[0] * activation_pairing
            row["root_static"] += root_activation * old_pairing - side * state[0] * activation_pairing
            row["root_source_velocity_abs"] += abs(root_source_velocity)
            row["root_receiver_velocity_abs"] += abs(root_receiver_velocity)
            row["root_receiver_velocity_signed"] += root_receiver_velocity
            row["mean_charge"] += activation.sum() / n * activation[1:][mask].sum()

    for side, mask in masks.items():
        row = rows[side]
        endpoint_values = endpoint[1:][mask]
        row["N"] = np.dot(endpoint_values, endpoint_values)
        row["root_correction"] = row["root_work"] - row["root_static"]
        row["bulk_commutator"] = 2 * row["fixed_work"] + row["mean_charge"] - row["root_work"]
        fixed_error = abs(row["fixed_work"] - row["N"] - row["fixed_movement"])
        moving_error = abs(row["moving_work"] - row["N"] - row["moving_loss"])
        scaled = {key + "_scaled": float(value) / normalization for key, value in row.items()}
        print(json.dumps(dict(kind=kind, base=base, n=n, T=T, side=side,
                              mask_size=int(mask.sum()), fixed_error=float(fixed_error),
                              moving_error=float(moving_error), **scaled)), flush=True)


if __name__ == "__main__":
    for argument in sys.argv[1:]:
        kind, base = argument.split("=")
        measure(kind, int(base))
