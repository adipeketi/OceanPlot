"""
==========================================================
OceanPlot

Validation Engine

Version : 1.0
==========================================================

This module validates user selections before the renderer
is called.

The renderer should NEVER validate inputs.
Its only job is to draw the figure.

==========================================================
"""


# ==========================================================
# Validation Status
# ==========================================================

VALID = "VALID"

WARNING = "WARNING"

ERROR = "ERROR"


# ==========================================================
# Suggested Actions
# ==========================================================

CONTINUE = "CONTINUE"

STOP = "STOP"

SWITCH_RENDERER = "SWITCH_RENDERER"


# ==========================================================
# Single Axis Renderer
# ==========================================================

def validate_single_axis(profiles):

    """
    Validate profiles before using the
    Single Axis renderer.
    """

    # ------------------------------------------
    # No variables selected
    # ------------------------------------------

    if len(profiles) == 0:

        return (

            ERROR,

            "No variables selected.\n\n"
            "Please add one or more variables.",

            STOP

        )

    # ------------------------------------------
    # Check number of datasets
    # ------------------------------------------

    datasets = set()

    for profile in profiles:

        datasets.add(profile.dataset_name)

    if len(datasets) > 1:

        return (

            WARNING,

            "The selected variables belong to\n"
            "multiple datasets.\n\n"

            "OceanPlot recommends using the\n"
            "Multiple X-Axis renderer.\n\n"

            "Would you like OceanPlot to switch\n"
            "to Multiple X-Axes automatically?",

            SWITCH_RENDERER

        )

    # ------------------------------------------
    # Everything OK
    # ------------------------------------------

    return (

        VALID,

        "",

        CONTINUE

    )


# ==========================================================
# Multiple X Axis Renderer
# ==========================================================

def validate_multi_xaxis(profiles):

    """
    Validate profiles before using the
    Multiple X-Axis renderer.
    """

    if len(profiles) == 0:

        return (

            ERROR,

            "No variables selected.\n\n"
            "Please add one or more variables.",

            STOP

        )

    return (

        VALID,

        "",

        CONTINUE

    )


# ==========================================================
# Multiple Panel Renderer
# ==========================================================

def validate_multi_panel(profiles):

    """
    Validate profiles before using the
    Multiple Panel renderer.
    """

    if len(profiles) == 0:

        return (

            ERROR,

            "No variables selected.\n\n"
            "Please add one or more variables.",

            STOP

        )

    return (

        VALID,

        "",

        CONTINUE

    )
