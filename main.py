"""First Taste: the moment one spoonful tells the whole kitchen the broth is ready.

An octopus chef is the only cook who never has to choose between tasks.
While the spoon rises to a blissful first taste, another arm fans the steam
so the chef hat stays crisp, chopsticks hoist a glossy curtain of noodles
to check their spring, and green onions rain down in a bright green scatter.
The remaining arms cradle the serving bowl and ferry the finishing touches:
a halved egg with a molten yolk, a dark sheet of nori, and chili oil for
heat. One big pot, eight busy arms, zero idle seconds, and a satisfied face
that says the seasoning needs nothing more. This entry ships that warm,
lantern-lit ramen kitchen as a single square illustration, read from the
PNG bundled beside this file and copied to the grader output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    served = destination.stat().st_size
    print(f"First Taste served: {destination} ({served} bytes, eight arms, one pot)")


if __name__ == "__main__":
    main()
