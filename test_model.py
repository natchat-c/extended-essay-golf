"""Fast physics checks; run with python -m unittest test_model."""
import json
import math
from pathlib import Path
import unittest


def load_model():
    notebook = json.loads(Path(__file__).with_name("Extended_Essay_Final.ipynb").read_text(encoding="utf-8"))
    scope = {}
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        exec(compile(source, "Extended_Essay_Final.ipynb", "exec"), scope)
        if "clubhead_speed" in scope:
            return scope
    raise AssertionError("Clubhead speed definition not found in notebook")


class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_model()

    def test_clubhead_speed_for_known_configurations(self):
        speed = self.model["clubhead_speed"]
        l1, l2 = self.model["l1"], self.model["l2"]
        self.assertAlmostEqual(speed(0, 0, 0, 0), 0)
        self.assertAlmostEqual(speed(0, 0, 2, 0), 2 * l1)
        self.assertAlmostEqual(speed(0, math.pi / 2, 1, 1), math.hypot(l1, l2))
        self.assertAlmostEqual(speed(0, math.pi, 1, 1), abs(l1 - l2))

    def test_torque_profiles_have_approximately_equal_impulses(self):
        duration = self.model["tf"]
        samples = 10000
        step = duration / samples
        for name in self.model["profiles"]:
            for joint in ("tau1", "tau2"):
                with self.subTest(profile=name, joint=joint):
                    torque = self.model[joint]
                    impulse = step * sum(torque((i + 0.5) * step, name) for i in range(samples))
                    reference = duration * torque(0, "constant")
                    # Amplitudes are rounded in the notebook, hence the 1% tolerance.
                    self.assertAlmostEqual(impulse / reference, 1.0, delta=0.01)


if __name__ == "__main__":
    unittest.main()
