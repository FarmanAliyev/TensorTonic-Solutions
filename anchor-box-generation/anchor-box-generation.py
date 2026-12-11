from math import sqrt

def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    """
    Returns a list of [x1, y1, x2, y2] anchor boxes.
    """

    stride = image_size / feature_size
    out = []
    for i in range(0, feature_size):
        for j in range(0, feature_size):
            cx = (j+0.5) * stride 
            cy = (i+0.5) * stride

            for s in scales:
                for r in aspect_ratios:
                    w = s * sqrt(r)
                    h = s / sqrt(r)

                    anchor = [cx - w/2, cy - h/2, cx + w/2, cy + h/2]
                    out.append(anchor)
    return out
                    