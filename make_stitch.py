import argparse
import os
import pyembroidery


def create_embroidery_file(out_path: str) -> None:
    pattern = pyembroidery.EmbPattern()

    # Basic border and inner box test stitches so output format is valid
    points = [
        (-80, -80), (80, -80), (80, 80), (-80, 80), (-80, -80),
        (-40, -40), (40, -40), (40, 40), (-40, 40), (-40, -40),
    ]
    for x, y in points:
        pattern.add_stitch_absolute(pyembroidery.STITCH, x, y)

    pattern.end()
    pyembroidery.write(pattern, out_path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--format",
        default="jef",
        choices=["jef", "dst", "pes", "exp"],
        help="Target embroidery format",
    )
    args = parser.parse_args()

    os.makedirs("output", exist_ok=True)
    out_file = os.path.join("output", f"embroidery_design.{args.format}")
    create_embroidery_file(out_file)
    print("Successfully created:", out_file)


if __name__ == "__main__":
    main()
