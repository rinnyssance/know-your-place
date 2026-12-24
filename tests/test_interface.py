"""Integration checks using a real Tk window. Requires a graphical desktop."""

import unittest
import tkinter as tk
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from game import Game
from scenes import SceneRenderer


class InterfaceTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.errors = []
        self.root.report_callback_exception = lambda *args: self.errors.append(args)
        self.game = Game(self.root)
        self.root.update()

    def tearDown(self):
        self.root.destroy()
        self.assertEqual(self.errors, [])

    def test_walk_and_resume(self):
        game = self.game
        game.walk_button.invoke()
        self.root.update()
        view = game.walk
        view.direct.invoke()
        self.root.update()
        view.talk.invoke()
        self.assertIn("Tami", view.message["text"])
        view.canvas.focus_force()
        view.canvas.event_generate("<Up>")
        self.root.update()
        position = view.world.position
        self.assertEqual(position, (240, 276))
        view.direct.invoke()
        self.root.update()
        game.answer_var.set("12 tsp")
        game.close_challenge()
        self.root.update()
        self.assertEqual(view.world.position, position)
        self.assertEqual(self.root.grab_current(), view.window)
        view.leave.invoke()
        view.close()
        game.destination_buttons["kitchen"].invoke()
        game.open_challenge()
        self.assertEqual(game.answer_var.get(), "12 tsp")
        game.submit()
        self.assertTrue(game.state.completed)

    def test_missing_walk_art(self):
        with TemporaryDirectory() as folder, patch("walk_view.ASSETS", Path(folder)):
            self.game.walk_button.invoke()
        self.assertIsNone(self.game.walk)
        self.assertIn("unavailable", self.game.story_text["text"])
        self.game.destination_buttons["kitchen"].invoke()
        self.assertEqual(self.game.state.location, "kitchen")

    def test_complete_flow_and_keyboard_modal(self):
        game = self.game
        self.root.focus_force()
        game.action_button.focus_set()
        game.action_button.event_generate("<Return>")
        self.root.update()
        self.assertEqual(game.state.location, "corner_store")
        game.action_button.event_generate("<Return>")
        self.root.update()
        self.assertTrue(game.state.challenge_open)
        self.assertEqual(self.root.grab_current(), game.modal_host)
        self.assertEqual(str(game.action_button["state"]), "disabled")
        game.submit()
        self.root.update()
        self.assertEqual(game.state.status, "format")
        game.answer_var.set("123")
        game.submit()
        game.hint()
        game.toggle_aid()
        self.root.update()
        game.back()
        game.open_challenge()
        self.root.update()
        self.assertEqual(game.answer_var.get(), "123")
        self.assertTrue(game.state.show_aid)
        game.answer_var.set("$1.33")
        game.submit()
        self.root.update()
        self.assertTrue(game.state.completed)
        for _ in range(3):
            game.alternate()
            self.root.update()
        game.close_challenge()
        game.back()
        self.root.update()
        self.assertEqual(game.state.location, "neighborhood")
        self.assertTrue(game.state.completed)
        self.assertIsNone(game.modal)

    def test_small_window_hint_scroll_and_focus_visibility(self):
        game = self.game
        self.root.geometry("960x780")
        game.enter_store()
        game.open_challenge()
        game.toggle_aid()
        for _ in range(4):
            game.hint()
            self.root.update()
        self.assertLessEqual(game.modal_host.winfo_height(), self.root.winfo_height()-80)
        # Deliberately constrain the viewport to exercise overflow at larger fonts.
        game.modal_host.place_configure(height=400)
        self.root.update()
        self.assertGreater(game.modal.winfo_reqheight(), game.modal_canvas.winfo_height())
        initial_scroll = game.modal_canvas.yview()[0]
        game.scroll_page(1)
        self.root.update()
        self.assertGreater(game.modal_canvas.yview()[0], initial_scroll)
        # Tab cycling stays inside the challenge, including reverse wrap.
        self.root.focus_force()
        game.modal_controls[-1].focus_set()
        self.root.update()
        game.modal_focus()
        self.root.update()
        self.assertEqual(self.root.focus_get(), game.modal_controls[0])
        game.modal_focus(True)
        self.root.update()
        self.assertEqual(self.root.focus_get(), game.modal_controls[-1])
        game.back()
        self.root.update()
        self.assertEqual(str(game.action_button["state"]), "normal")

    def test_owner_scene_loading_and_invalid_asset_fallback(self):
        with TemporaryDirectory() as directory:
            path = Path(directory)
            image = tk.PhotoImage(width=480, height=320)
            image.put("#24563B", to=(0, 0, 480, 320))
            image.write(str(path / "neighborhood.png"), format="png")
            (path / "corner_store.png").write_text("not a png", encoding="utf-8")
            with patch("scenes.ASSET_DIR", path):
                renderer = SceneRenderer(self.game.canvas)
            self.assertIn("neighborhood", renderer.images)
            self.assertNotIn("corner_store", renderer.images)
            self.assertEqual(len(renderer.asset_warnings), 1)
            renderer.draw("neighborhood")
            self.assertIsNotNone(renderer.display_image)
            renderer.draw("corner_store")
            self.assertGreater(len(self.game.canvas.find_all()), 10)
            small = tk.PhotoImage(width=16, height=16)
            small.write(str(path / "corner_store.png"), format="png")
            with patch("scenes.ASSET_DIR", path):
                renderer = SceneRenderer(self.game.canvas)
            self.assertIn("expected 480 x 320", renderer.asset_warnings[0])

    def test_coin_buttons_draft_and_submission(self):
        game = self.game
        game.enter_store()
        game.open_challenge()
        game.answer_var.set("120")
        game.toggle_coins()
        self.root.update()
        self.assertEqual(game.answer_var.get(), "120")
        self.assertEqual(str(game.coin_remove_buttons[1]["state"]), "disabled")
        game.coin_add_buttons[1].invoke()
        self.root.update()
        self.assertEqual(str(game.coin_remove_buttons[1]["state"]), "normal")
        game.coin_remove_buttons[1].invoke()
        self.root.update()
        self.assertEqual(game.state.coin_total, 0)
        for value, count in ((25, 4), (10, 3), (1, 3)):
            for _ in range(count):
                game.coin_add_buttons[value].invoke()
        self.assertIn("133¢ = $1.33", game.coin_total_label.cget("text"))
        game.close_challenge()
        game.open_challenge()
        self.root.update()
        self.assertEqual(game.state.coin_total, 133)
        game.use_coins()
        self.root.update()
        self.assertEqual(game.answer_var.get(), "133")
        self.assertFalse(game.state.completed)
        game.submit()
        self.root.update()
        self.assertTrue(game.state.completed)

    def test_grocery_and_kitchen_keep_independent_progress(self):
        game = self.game
        self.root.geometry("960x780")
        game.destination_buttons["grocery"].invoke()
        game.action_button.invoke()
        self.root.update()
        game.bag_buttons["small"].invoke()
        game.answer_var.set("50")
        game.submit()
        game.hint()
        game.toggle_aid()
        self.root.update()
        self.assertEqual(game.state.status, "retry")
        game.close_challenge()
        game.back()
        game.destination_buttons["kitchen"].invoke()
        game.action_button.invoke()
        game.toggle_aid()
        for _ in range(4):
            game.hint()
            self.root.update()
        game.answer_var.set("4")
        game.submit()
        self.root.update()
        self.assertEqual(game.state.status, "retry")
        game.answer_var.set("12 teaspoons")
        game.submit()
        self.root.update()
        self.assertTrue(game.state.completed)
        game.alternate()
        game.close_challenge()
        game.back()
        self.assertIn("Complete", game.destination_buttons["kitchen"].cget("text"))
        game.destination_buttons["grocery"].invoke()
        game.open_challenge()
        self.root.update()
        self.assertEqual(game.state.choice, "small")
        self.assertEqual(game.answer_var.get(), "50")
        self.assertEqual(game.state.hint_level, 1)
        self.assertFalse(game.state.completed)
        game.bag_buttons["large"].invoke()
        game.answer_var.set("$0.30/oz")
        game.submit()
        self.root.update()
        self.assertTrue(game.state.completed)
        self.assertTrue(game.sessions["kitchen"].completed)
        self.assertFalse(game.sessions["corner_store"].completed)
        game.close_challenge()
        game.back()
        self.assertIn("2 OF 3", game.header_status.cget("text"))

    def test_new_scenes_and_owner_image_slots(self):
        with TemporaryDirectory() as directory:
            path = Path(directory)
            image = tk.PhotoImage(width=480, height=320)
            image.put("#24563B", to=(0, 0, 480, 320))
            for name in ("grocery", "kitchen"):
                self.game.renderer.draw(name)
                self.assertGreater(len(self.game.canvas.find_all()), 20)
                image.write(str(path / f"{name}.png"), format="png")
            with patch("scenes.ASSET_DIR", path):
                renderer = SceneRenderer(self.game.canvas)
            for name in ("grocery", "kitchen"):
                self.assertIn(name, renderer.images)
                renderer.draw(name)
            self.assertEqual(renderer.asset_warnings, [])


if __name__ == "__main__":
    unittest.main()
