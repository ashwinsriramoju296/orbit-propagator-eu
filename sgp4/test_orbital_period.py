import unittest

from sgp4.conveniences import orbital_period_minutes
from sgp4.earth_gravity import wgs72
from sgp4.io import twoline2rv


class TestOrbitalPeriod(unittest.TestCase):
    def test_iss_period(self):
        line1 = '1 25544U 98067A   19366.82137887  .00016717  00000-0  10270-3 0  9129'
        line2 = '2 25544  51.6392  96.6358 0005156  88.7140 271.4601 15.49497216  6061'
        sat = twoline2rv(line1, line2, wgs72)
        period = orbital_period_minutes(sat)
        self.assertGreater(period, 90.0)
        self.assertLess(period, 95.0)


if __name__ == '__main__':
    unittest.main()
