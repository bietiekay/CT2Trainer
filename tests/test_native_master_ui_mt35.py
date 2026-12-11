"""MT-35: reachable waiting controls and horizontal table navigation."""
from __future__ import annotations

import unittest

try:
    import tkinter as tk
except ImportError:  # pragma: no cover
    tk = None

from test_native_master_ui_mt26 import _Mt26Base


@unittest.skipIf(tk is None, "tkinter not available")
class WaitingLayoutTests(_Mt26Base):
    def setUp(self):
        super().setUp()
        self.previous_scaling = float(self.root.tk.call("tk", "scaling"))
        self.addCleanup(self.root.tk.call, "tk", "scaling",
                        self.previous_scaling)

    def _layout(self, *, width=900, scaling=None):
        if scaling is not None:
            self.root.tk.call("tk", "scaling", scaling)
        app = self._app()
        window = self._window(app, self._multi_compiler())
        self.root.geometry(f"{width}x700")
        self.root.update()
        return window

    def test_narrow_window_keeps_actions_in_more_and_all_columns_scrollable(self):
        window = self._layout()
        self.assertTrue(window._toolbar_compact)
        self.assertEqual(window._utility_row.winfo_manager(), "")
        labels = [window._more_menu.entrycget(i, "label")
                  for i in range(window._more_menu.index("end") + 1)]
        self.assertEqual(labels, ["UI flow", "State folder…",
                                  "Debug log…", "Project page"])
        self.assertTrue(self.root.bind("<Alt-m>"))
        self.assertEqual(str(window._table_hscroll.cget("orient")),
                         "horizontal")
        before = window._table_tree.xview()
        self.assertLess(before[1], 1.0)
        self.assertTrue(window._table_tree.bind("<Alt-Right>"))
        window._scroll_table_horizontal(1)
        self.assertGreater(window._table_tree.xview()[0], before[0])
        window._scroll_table_horizontal(-1)
        self.assertEqual(window._table_tree.xview()[0], 0.0)

    def test_wide_resize_restores_direct_secondary_actions(self):
        window = self._layout()
        self.assertTrue(window._toolbar_compact)
        self.root.geometry("1400x700")
        self.root.update()
        self.assertFalse(window._toolbar_compact)
        self.assertEqual(window._utility_row.winfo_manager(), "pack")

    def test_high_dpi_keeps_primary_buttons_inside_the_window(self):
        window = self._layout(scaling=2.0)
        self.assertTrue(window._toolbar_compact)
        self.assertGreaterEqual(self.root.minsize()[1], 600)
        for widget in self._widgets(window._waiting_frame):
            if not isinstance(widget, (tk.Button, tk.Menubutton, tk.Entry)) \
                    or not widget.winfo_ismapped():
                continue
            self.assertGreater(widget.winfo_width(), 0)
            self.assertGreaterEqual(widget.winfo_rootx(), self.root.winfo_rootx())
            self.assertLessEqual(widget.winfo_rootx() + widget.winfo_width(),
                                 self.root.winfo_rootx() + self.root.winfo_width())
        for label in ("Close", "Load table", "Folders…", "Rescan"):
            matches = [w for w in self._widgets(window._waiting_frame)
                       if isinstance(w, tk.Button)
                       and str(w.cget("text")) == label]
            self.assertEqual(len(matches), 1)
            widget = matches[0]
            self.assertGreaterEqual(widget.winfo_rootx(), self.root.winfo_rootx())
            self.assertLessEqual(widget.winfo_rootx() + widget.winfo_width(),
                                 self.root.winfo_rootx() + self.root.winfo_width())
        self.assertGreater(window._table_tree.winfo_height(), 120)
        self.assertLess(window._table_tree.xview()[1], 1.0)

    @staticmethod
    def _widgets(parent):
        for child in parent.winfo_children():
            yield child
            yield from WaitingLayoutTests._widgets(child)
