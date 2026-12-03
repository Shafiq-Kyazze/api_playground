"""Redaction model wrapper for entity extraction and text sanitization."""

from gliner2 import GLiNER2

from src import logger


class RedactionModel:
    """Wrapper around the GLiNER2 model used to detect and redact PII-like entities."""

    def __init__(self, model_name: str = "fastino/gliner2-privacy-filter-PII-multi"):
        """Initialize the model used for entity extraction.

        Args:
            model_name (str): Hugging Face model identifier to load.
        """
        self.model = GLiNER2.from_pretrained(model_name)

    def extract_entities(
        self,
        text: str,
        labels: list,
        threshold: float = 0.5,
        include_confidence=True,
        include_spans=True,
    ) -> dict:
        """Extract entities from the provided text.

        Args:
            text (str): Input text to analyze.
            labels (list): Entity label names to look for.
            threshold (float): Confidence cutoff for returning entities.
            include_confidence (bool): Whether to include confidence scores in the output.
            include_spans (bool): Whether to include span positions in the output.

        Returns:
            dict: Dictionary of extracted entities and metadata.
        """
        result = self.model.extract_entities(
            text,
            labels,
            threshold=threshold,
            include_confidence=include_confidence,
            include_spans=include_spans,
        )
        logger.debug(f"Extracted entities: {result}")
        return result

    def redact_entities(
        self,
        text: str,
        labels: list,
        threshold: float,
    ) -> tuple[str, dict]:
        """Redact text by replacing matched entities with label tags.

        Args:
            text (str): Text to redact.
            labels (list): Entity labels to redact.
            threshold (float): Confidence cutoff used for entity detection.

        Returns:
            tuple[str, dict]: Redacted text with detected entities replaced by uppercase label tokens and extraction metadata.
        """
        extraction = self.extract_entities(text=text, labels=labels, threshold=threshold)
        spans = []
        entities = extraction.get("entities", {})
        if entities:
            for entity_label, values in entities.items():
                for value in values:
                    start_index = value["start"]
                    end_index = value["end"]
                    spans.append((start_index, end_index, entity_label))
            spans.sort(key=lambda s: s[0], reverse=True)
            redacted = text
            for start_index, end_index, entity_label in spans:
                redacted = redacted[:start_index] + f"[{entity_label.upper()}]" + redacted[end_index:]
        else:
            logger.info("No entities found to redact.")
            return text, extraction
        return redacted, extraction
