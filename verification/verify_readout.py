"""Deterministic finite checks for passive NOON sign readout."""

import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import cos, exp, factorial, pi, prod, sin, sqrt
from pathlib import Path
import random


TOLERANCE = 2e-12


def occupations(photons, ports):
    """Yield Fock occupations using the stars-and-bars representation."""
    for walls in combinations(range(photons + ports - 1), ports - 1):
        endpoints = (-1, *walls, photons + ports - 1)
        yield tuple(right - left - 1 for left, right in zip(endpoints, endpoints[1:]))


def port_mask(counts):
    return sum(1 << index for index, count in enumerate(counts) if count)


def multiply_powers(weights, counts):
    product = 1
    for weight, count in zip(weights, counts):
        product *= weight**count
    return product


def fock_records(u, v, photons, phase):
    """Form probabilities and cross terms from normalized Fock amplitudes."""
    ports = len(u)
    cross_terms = [0j] * (1 << ports)
    baselines = [0.0] * (1 << ports)
    probabilities = [0.0] * (1 << ports)
    phase_factor = complex(cos(phase), sin(phase))
    for counts in occupations(photons, ports):
        coefficient = factorial(photons)
        for count in counts:
            coefficient //= factorial(count)
        mask = port_mask(counts)
        amplitude_u = sqrt(coefficient) * multiply_powers(u, counts)
        amplitude_v = sqrt(coefficient) * multiply_powers(v, counts)
        cross_terms[mask] += amplitude_u.conjugate() * amplitude_v
        baselines[mask] += (abs(amplitude_u)**2 + abs(amplitude_v)**2) / 2
        probabilities[mask] += abs(amplitude_u + phase_factor * amplitude_v)**2 / 2
    return cross_terms, baselines, probabilities


def occupancy_transform(weights, photons):
    """Invert subset sums to obtain exact-support multinomial weights."""
    ports = len(weights)
    support_weights = [
        sum(weights[index] for index in range(ports) if mask & (1 << index)) ** photons
        for mask in range(1 << ports)
    ]
    for index in range(ports):
        bit = 1 << index
        for mask in range(1 << ports):
            if mask & bit:
                support_weights[mask] -= support_weights[mask ^ bit]
    return support_weights


def inner(left, right):
    return sum(x.conjugate() * y for x, y in zip(left, right))


def normalize(column):
    norm = sqrt(inner(column, column).real)
    return [entry / norm for entry in column]


def complex_columns(ports, rng):
    first = normalize([complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(ports)])
    second = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(ports)]
    overlap = inner(first, second)
    perpendicular = [y - overlap * x for x, y in zip(first, second)]
    return first, normalize(perpendicular)


def refined_cross_bound(weights, photons):
    weight_sum = sum(map(abs, weights))
    if not weight_sum:
        return 0
    probabilities = [abs(value) / weight_sum for value in weights]
    cross_weights = [value / weight_sum for value in weights]
    early_draws = photons // 2
    bound = 0
    for mask, probability in enumerate(occupancy_transform(probabilities, early_draws)):
        ports = [index for index in range(len(weights)) if mask & (1 << index)]
        occupied_mass = sum(probabilities[index] for index in ports)
        occupied_cross = sum(cross_weights[index] for index in ports)
        bound += probability * (1 - occupied_mass + abs(occupied_cross))**(photons - early_draws)
    return weight_sum**photons * bound


def normalized_fisher(cross, probabilities, phase):
    factor = complex(cos(phase), sin(phase))
    return sum(
        (factor * amplitude).imag**2 / probability
        for amplitude, probability in zip(cross, probabilities)
        if probability > TOLERANCE
    )


def varied_network_checks():
    rng = random.Random(21)
    max_support_error = 0.0
    max_probability_error = 0.0
    count = 0
    for ports in range(2, 7):
        for photons in range(2, 6):
            for _ in range(3):
                u, v = complex_columns(ports, rng)
                assert abs(inner(u, v)) < TOLERANCE
                assert abs(inner(u, u) - 1) < TOLERANCE
                assert abs(inner(v, v) - 1) < TOLERANCE
                cross_weights = [x.conjugate() * y for x, y in zip(u, v)]
                phase = rng.uniform(0, 2 * pi)
                factor = complex(cos(phase), sin(phase))
                direct_cross, baselines, probabilities = fock_records(u, v, photons, phase)
                _, _, opposite = fock_records(u, v, photons, phase + pi)
                support_cross = occupancy_transform(cross_weights, photons)
                support_error = max(abs(x - y) for x, y in zip(direct_cross, support_cross))
                phase_probabilities = [
                    baseline + (factor * amplitude).real
                    for baseline, amplitude in zip(baselines, support_cross)
                ]
                probability_error = max(abs(x - y) for x, y in zip(probabilities, phase_probabilities))
                total_variation = sum(abs(x - y) for x, y in zip(probabilities, opposite)) / 2
                cross_norm = sum(map(abs, support_cross))
                assert support_error < TOLERANCE
                assert probability_error < TOLERANCE
                assert abs(sum(probabilities) - 1) < TOLERANCE
                assert abs(sum(opposite) - 1) < TOLERANCE
                assert abs(total_variation - sum(abs((factor * x).real) for x in support_cross)) < TOLERANCE
                assert all(abs(amplitude) <= baseline + TOLERANCE
                           for baseline, amplitude in zip(baselines, support_cross))
                assert total_variation <= cross_norm + TOLERANCE
                assert cross_norm <= refined_cross_bound(cross_weights, photons) + TOLERANCE
                assert normalized_fisher(support_cross, probabilities, phase) <= 2 * cross_norm + TOLERANCE
                max_support_error = max(max_support_error, support_error)
                max_probability_error = max(max_probability_error, probability_error)
                count += 1
    return {
        "cases": count,
        "photon_range": [2, 5],
        "port_range": [2, 6],
        "max_support_error": f"{max_support_error:.2e}",
        "max_phase_probability_error": f"{max_probability_error:.2e}",
    }


def signed_click_counts(photons, split_ports, half=0.5):
    """Track mean signed mass at each positive-arm click count."""
    masses = [2 * half]
    for n in range(photons):
        updated = [0] * (min(n + 1, split_ports) + 1)
        for clicks, mass in enumerate(masses):
            contribution = mass * half * (split_ports - clicks) / split_ports
            updated[clicks] += contribution
            if clicks < split_ports:
                updated[clicks + 1] += contribution
        masses = updated
    return masses


def count_readout_cross(photons, weights, efficiency):
    """Sum cross terms by support after independently losing photons."""
    size = len(weights)
    cross = [Fraction(0)] * (1 << size)
    for counts in occupations(photons, size):
        coefficient = factorial(photons)
        for count in counts:
            coefficient //= factorial(count)
        occupation_cross = coefficient * multiply_powers(weights, counts)
        not_seen = [(1 - efficiency)**count for count in counts]
        for mask in range(1 << size):
            probability = prod(
                1 - missed if mask & (1 << index) else missed
                for index, missed in enumerate(not_seen)
            )
            cross[mask] += occupation_cross * probability
    return cross


def dark_count_score(cross, split_ports, photons, dark_probability):
    """Enumerate the extra positive-arm clicks after threshold detection."""
    split_mask = (1 << split_ports) - 1
    score = Fraction(0)
    for original, amplitude in enumerate(cross):
        original &= split_mask
        missing = split_mask ^ original
        dark = missing
        while True:
            probability = (
                dark_probability**dark.bit_count()
                * (1 - dark_probability)**(missing.bit_count() - dark.bit_count())
            )
            parity = (photons - (original | dark).bit_count()) % 2
            score += amplitude * probability * (-1)**parity
            if not dark:
                break
            dark = (dark - 1) & missing
    return score


def exact_receiver_checks():
    one_arm_cases = 0
    for split_ports in range(1, 6):
        for photons in range(1, 11):
            cross_weights = [Fraction(1, 2 * split_ports)] * split_ports + [Fraction(-1, 2)]
            support_cross = occupancy_transform(cross_weights, photons)
            signed_counts = signed_click_counts(photons, split_ports, Fraction(1, 2))
            split_mask = (1 << split_ports) - 1
            direct_signed_counts = [Fraction(0)] * len(signed_counts)
            for mask, amplitude in enumerate(support_cross):
                clicks = (mask & split_mask).bit_count()
                if clicks <= photons:
                    direct_signed_counts[clicks] += (-1)**(photons - clicks) * amplitude
                else:
                    assert amplitude == 0
            assert signed_counts == direct_signed_counts
            assert min(signed_counts) >= 0
            one_arm_cases += 1

    two_port_cases = 24
    for photons in range(1, two_port_cases + 1):
        support_cross = occupancy_transform([Fraction(1, 2), Fraction(-1, 2)], photons)
        visibility = sum(map(abs, support_cross))
        expected = Fraction(2 if photons % 2 else 4, 2**photons)
        assert visibility == expected

    noise_cases = 0
    for split_ports in range(1, 4):
        for photons in range(1, 5):
            cross_weights = [Fraction(1, 2 * split_ports)] * split_ports + [Fraction(-1, 2)]
            ideal_cross = occupancy_transform(cross_weights, photons)
            signed_counts = signed_click_counts(photons, split_ports, Fraction(1, 2))
            for efficiency in (Fraction(2, 3), Fraction(1)):
                lossy_cross = count_readout_cross(photons, cross_weights, efficiency)
                assert lossy_cross == [efficiency**photons * amplitude for amplitude in ideal_cross]
                dark_probability = Fraction(1, 7)
                exact_score = dark_count_score(lossy_cross, split_ports, photons, dark_probability)
                expected_score = efficiency**photons * sum(
                    mass * (1 - 2 * dark_probability)**(split_ports - clicks)
                    for clicks, mass in enumerate(signed_counts)
                )
                assert exact_score == expected_score
                noise_cases += 1
    return {
        "one_arm_exact_rational_cases": one_arm_cases,
        "two_port_exact_rational_cases": two_port_cases,
        "loss_and_independent_dark_count_cases": noise_cases,
    }


def critical_window_checks():
    records = []
    for alpha in (0.25, 1.0, 2.0):
        limit = exp(-1 / (4 * alpha))
        previous_error = float("inf")
        for photons in (40, 160, 640):
            modes = round(alpha * photons**2)
            contrast = sum(signed_click_counts(photons, modes - 1))
            error = abs(contrast - limit)
            assert error < previous_error
            previous_error = error
            records.append({
                "alpha": alpha,
                "photons": photons,
                "threshold_modes": modes,
                "one_arm_contrast": round(contrast, 8),
                "critical_limit": round(limit, 8),
            })
        assert previous_error < 0.002
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-results", action="store_true", help="refresh the saved JSON results")
    args = parser.parse_args()
    results = {
        "complex_networks": varied_network_checks(),
        "exact_receivers": exact_receiver_checks(),
        "critical_window": critical_window_checks(),
    }
    output = json.dumps(results, indent=2) + "\n"
    if args.write_results:
        Path(__file__).with_name("results.json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
