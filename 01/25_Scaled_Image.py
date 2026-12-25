def scale_image(size: str, scale: float) -> str:
    w, h = map(int, size.split("x"))
    w *= scale
    h *= scale
    return f"{int(w)}x{int(h)}"
