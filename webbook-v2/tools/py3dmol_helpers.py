"""Helpers for py3Dmol viewers in the webbook notebooks.

Needs only IPython (no Psi4), so notebooks that run in Google Colab can use it.

Usage:
    import py3dmol_helpers as vh
    vh.rotate_only(view)      # instead of view.show()

psi4_helpers.py imports rotate_only from here, so ph.rotate_only(view) works too.
"""

import IPython.display


def rotate_only(view):
    """Show a py3Dmol view that readers can rotate but not zoom or pan.

    Use it in place of view.show(), as the last line of the viewer code:

        vh.rotate_only(view)      # instead of view.show()

    Zooming and panning are blocked so every reader keeps the view the author set up.
    Works for single viewers and for linked viewer grids (viewergrid=..., linked=True).
    """
    view.show()
    IPython.display.display(IPython.display.HTML(_lock_script(view.uniqueid)))


def _lock_script(uid):
    """JavaScript that lets only a plain one-finger or left-button drag reach viewer uid."""
    return f"""<script>
(function () {{
  var el = document.getElementById("3dmolviewer_{uid}");
  if (!el) return;
  var stop = function (e) {{ e.stopPropagation(); }};
  var modified = function (e) {{ return e.shiftKey || e.ctrlKey || e.metaKey || e.altKey; }};
  // Scroll wheel and trackpad pinch: never reach the viewer, so the page scrolls instead
  el.addEventListener("wheel", stop, true);
  // Only a plain left-button drag (rotate) gets through
  el.addEventListener("mousedown", function (e) {{ if (e.button !== 0 || modified(e)) stop(e); }}, true);
  el.addEventListener("mousemove", function (e) {{ if (modified(e)) stop(e); }}, true);
  el.addEventListener("contextmenu", function (e) {{ e.preventDefault(); }}, true);
  // Touch: one finger rotates; two- and three-finger zoom and pan are blocked
  ["touchstart", "touchmove"].forEach(function (t) {{
    el.addEventListener(t, function (e) {{ if (e.touches.length > 1) stop(e); }}, true);
  }});
}})();
</script>"""
