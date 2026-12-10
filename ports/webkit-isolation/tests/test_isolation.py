import unittest
from unittest.mock import call, patch

import isolation


class RunPhaseTests(unittest.TestCase):
    def test_macos_runs_each_role_in_its_own_process(self):
        stores = ["store-a", "store-b"]
        with (
            patch.object(isolation.sys, "platform", "darwin"),
            patch.object(isolation.subprocess, "run") as run,
        ):
            isolation.run_phase("probe", "http://127.0.0.1:8000", "seed", "data", stores)

        self.assertEqual(
            run.call_args_list,
            [
                call(
                    ["probe", "http://127.0.0.1:8000", "seed", "data", *stores, role],
                    check=True,
                    timeout=50,
                )
                for role in sorted(isolation.ROLES)
            ],
        )

    def test_other_platforms_keep_the_multi_role_process(self):
        stores = ["store-a", "store-b"]
        with (
            patch.object(isolation.sys, "platform", "linux"),
            patch.object(isolation.subprocess, "run") as run,
        ):
            isolation.run_phase("probe", "http://127.0.0.1:8000", "seed", "data", stores)

        run.assert_called_once_with(
            ["probe", "http://127.0.0.1:8000", "seed", "data", *stores],
            check=True,
            timeout=50,
        )


if __name__ == "__main__":
    unittest.main()
