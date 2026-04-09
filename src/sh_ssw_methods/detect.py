from .u_anom import detect_ssw_u_anom

METHODS = {
	'u_anom' : detect_ssw_u_anom,
}

def available_methods() -> tuple[str, ...]:
    return tuple(sorted(METHODS))

_REQUIRED_DATA_HELP = {
    "u_anom": "data must be an xarray.DataArray of daily wind with a time dimension.",
}

def detect(data: Any, method: str, **params):
    """Dispatch to one of the package's SSW detectors.

    Parameters
    ----------
    data
        Method-specific input data supplied by the caller.
    method
        Name of the detection method. See ``available_methods()``.
    **params
        Keyword arguments forwarded to the chosen detection function.

    Returns
    -------
    tuple
        ``(events_df, event_dates)`` from the selected detector.
    """
    key = method.strip().lower()
    if key not in METHODS:
        supported = ', '.join(available_methods())
        raise ValueError(f"Unknown method {method!r}. Available methods: {supported}")

    func = METHODS[key]

    return func(data, **params)

