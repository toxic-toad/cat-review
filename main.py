"""What the cat would say, if it bothered to write a review."""

REVIEW = (
    "Four stars. The food service is slow, my bed is now a laptop, "
    "and the door policy is chaos. The 3am zoomies stay mine."
)

if __name__ == "__main__":
    print(REVIEW)
    assert len(REVIEW) <= 120
