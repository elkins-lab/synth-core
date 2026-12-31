import unittest

import numpy as np

from synth_core.signal_processing import add_gaussian_noise, compute_fsc


class TestSignalProcessing(unittest.TestCase):
    def test_fsc_with_noise(self) -> None:
        """
        Verify that FSC correctly identifies resolution when noise is added.
        """
        shape = (32, 32, 32)
        voxel_size = (1.0, 1.0, 1.0)
        # Create a signal that drops off
        z, y, x = np.indices(shape)
        cz, cy, cx = 16, 16, 16
        r2 = (z - cz) ** 2 + (y - cy) ** 2 + (x - cx) ** 2
        signal = np.exp(-r2 / 10.0)

        np.random.seed(0)
        # Add noise to two "half-maps"
        snr = 1.0
        map1 = add_gaussian_noise(signal, snr)
        map2 = add_gaussian_noise(signal, snr)

        freqs, fsc = compute_fsc(map1, map2, voxel_size)

        # The frequency axis was returned and then ignored, which newer ruff
        # flags (RUF059). Check it instead of silencing it: one frequency per
        # shell, non-negative and ascending.
        assert len(freqs) == len(fsc)
        assert np.all(freqs >= 0)
        assert np.all(np.diff(freqs) > 0)

        # FSC should be high at low frequencies and drop at high frequencies.
        self.assertGreater(float(fsc[0]), 0.5)
        self.assertLess(float(np.mean(fsc[len(fsc) // 2 :])), 0.5)

    def test_large_maps_are_not_overwritten(self) -> None:
        """
        NumPy before 2.3.2 on Python 3.14 can reuse arrays of 256 KiB or more that are
        still in use (numpy/numpy#28681). Unrelated maps must stay uncorrelated and intact.
        """
        rng = np.random.default_rng(0)
        # Separate arrays: NumPy only reuses arrays that own their memory
        data1 = rng.normal(size=(48, 48, 48))
        data2 = rng.normal(size=(48, 48, 48))
        assert data1.flags.owndata and data2.flags.owndata
        before1, before2 = data1.copy(), data2.copy()

        _, fsc = compute_fsc(data1, data2, (1.0, 1.0, 1.0))
        self.assertLess(abs(float(np.mean(fsc[len(fsc) // 2 :]))), 0.1)

        noisy = add_gaussian_noise(data1, 1.0)
        self.assertAlmostEqual(float(np.std(noisy - data1)), 1.0, delta=0.05)
        np.testing.assert_array_equal(data1, before1)
        np.testing.assert_array_equal(data2, before2)
