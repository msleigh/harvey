"""Functions related to boundary conditions."""

import hvy_global_bcon_data as bcon

# The integer codes are part of the interface to harvey.f90.
BCON_TYPES = {"dirichlet": 0, "neumann": 1}
ICON_TYPES = {
    "gaussian": (1, "time"),
    "sin": (2, "value"),
    "chevron": (3, "value"),
    "constant": (4, "value"),
    "cos": (5, "value"),
}


def setup():
    """Set up boundary and initial conditions."""
    for name, boundary in (("inner", bcon.inner), ("outer", bcon.outer)):
        boundary_type = boundary["type"]
        try:
            boundary["itype"] = BCON_TYPES[boundary_type]
        except (KeyError, TypeError):
            message = (
                f"Incorrect {name} boundary type: {boundary_type}. "
                'Specify "dirichlet" or "neumann".'
            )
            raise ValueError(message) from None

    initial_type = bcon.icon["type"]
    if initial_type is None:
        icontype, iconval = 0, 0.0
    else:
        try:
            icontype, value_key = ICON_TYPES[initial_type]
        except (KeyError, TypeError):
            message = f"Initial condition type not coded: {initial_type}."
            raise ValueError(message) from None
        iconval = bcon.icon[value_key]

    bcon.icon["itype"] = icontype
    bcon.icon["ival"] = iconval
