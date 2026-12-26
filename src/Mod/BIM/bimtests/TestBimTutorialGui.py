# SPDX-License-Identifier: LGPL-2.1-or-later

import unittest

from bimcommands.BimTutorial import _parse_tutorial


class TestBimTutorialGui(unittest.TestCase):
    block = (
        '<p><b>Tutorial steps</b> </p> <div class="infotext">Action</div>'
        '<i><div class="goal1">{}</div></i><i><div class="goal2"></div></i>'
    )

    def test_step_alignment(self):
        for br in ("<br>", "<br/>", "<br />"):
            with self.subTest(br=br):
                gap = f"<p>{br} </p><p>{br} </p> "
                page = self.block.format("")
                page += gap + "First" + self.block.format("Wall")
                page += gap + "Second" + self.block.format("Roof")
                descriptions, goal1, goal2 = _parse_tutorial(page)
                self.assertEqual(descriptions, ["", "First", "Second"])
                self.assertEqual(goal1, ["", "Wall", "Roof"])
                self.assertEqual(goal2, ["", "", ""])

    def test_missing_steps_or_goals(self):
        intro = self.block.format("")
        step = "<p><br> </p><p><br> </p> Text" + self.block.format("Wall")
        for page in ("", intro, intro + step.replace("goal2", "missing")):
            with self.subTest(page=page):
                with self.assertRaises(ValueError):
                    _parse_tutorial(page)
