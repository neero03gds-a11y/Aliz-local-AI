"""Create a lossless six-layer source decomposition for the accepted v16 target.

The proven v14 extractor is reused unchanged at runtime.  Only the immutable
source and the versioned output paths are redirected.  No replacement pixels
or generated texture are introduced.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


HERE = Path(__file__).resolve().parent
V14_SCRIPT = HERE / "extract_concept_source_layers_v14.py"
V16_SOURCE = (
    HERE.parent.parent
    / "References"
    / "digital-ocean-v16-1plus7-target-pending-review.png"
)
V16_OUTPUT = HERE.parent / "SourceTextures" / "v16" / "concept-layers"


def load_v14_extractor():
    spec = spec_from_file_location("digital_ocean_v14_extractor", V14_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load v14 extractor: {V14_SCRIPT}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    extractor = load_v14_extractor()
    extractor.SOURCE = V16_SOURCE
    extractor.OUTPUT = V16_OUTPUT
    extractor.METRICS = V16_OUTPUT / "source-layer-metrics.json"
    extractor.main()


if __name__ == "__main__":
    main()
