"""Tests for update_profile.py (no network)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

import update_profile as up  # noqa: E402  pylint: disable=wrong-import-position


def test_template_folders_skips_support_folders():
    paths = [
        "README.md",
        "LICENSE",
        "tools/check-gallery.ps1",
        "Simple_Bar_Chart/Simple_Bar_Chart.json",
        "Simple_Bar_Chart/README.md",
        "Calendar_Heatmap/Calendar_Heatmap.Report/definition.pbir",
        "Calendar_Heatmap/Calendar_Heatmap.pbip",
        "Multiples_Tarjetas/Multiples_Tarjetas.pbix",
        "Multiples_Tarjetas/preview.gif",
        "Only_Docs/README.md",
    ]
    assert up.template_folders(paths) == [
        "Calendar_Heatmap",
        "Multiples_Tarjetas",
        "Simple_Bar_Chart",
    ]


def test_template_folders_matches_extension_case_insensitively():
    assert up.template_folders(["Old/Spec.JSON"]) == ["Old"]


def test_repos_list_includes_visual_calculations_gallery():
    lineas = up.render_repos([{"name": "PowerBI-VisualCalculations", "stargazerCount": 0}])
    assert any(
        "[PowerBI-VisualCalculations](https://github.com/CSalcedoDataBI/PowerBI-VisualCalculations)"
        in linea
        for linea in lineas
    )


def test_activity_count_uses_template_list():
    linea = up.render_actividad({"repos": 1, "commits": 2}, ["p"], ["a", "b"])[0]
    assert "<b>2</b> plantillas Deneb" in linea
