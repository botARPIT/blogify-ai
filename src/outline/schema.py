from pydantic import BaseModel, Field, model_validator

class OutlineSection(BaseModel):
    id: str = Field(
        json_schema_extra = {
            "description": "Stable identifier for the section"
        }
    )
    heading: str = Field(
        max_length = 80,
        json_schema_extra = {
            "description": "Heading of the section"
        }
    )
    goal: str = Field(
        max_length = 200,
        json_schema_extra = {
            "description": "What does this section achieves"
        }
    )
        
    target_words: int = Field(
        ge = 80,
        le = 350
    )

class OutlineSchema(BaseModel):
    title: str = Field(
        max_length = 120
        )
    sections: list[OutlineSection] = Field(
        min_length = 3,
        max_length = 7
        )
    estimated_total_words: int = Field(
        ge = 200
    )
    
    @model_validator(mode="after")
    def validate_outline(self):
        total = sum(section.target_words for section in self.sections)
        if total != self.estimated_total_words:
            raise ValueError(
                f"estimated_total_words ({self.estimated_total_words})"
                f"must equal sum of section target_words ({total})"
            )
        
        
        ids = [section.id for section in self.sections]
        if len(ids) != len(set(ids)):
            raise ValueError("Each section.id must be unique")    
        return self
    
valid_outline = {
    "title": "How Vector Databases Power Modern AI Systems",
    "sections": [
        {
            "id": "intro",
            "heading": "Introduction",
            "goal": "Explain why vector databases matter",
            "target_words": 150
        },
        {
            "id": "how_it_works",
            "heading": "How Vector Databases Work",
            "goal": "Describe embeddings and similarity search",
            "target_words": 200
        },
        {
            "id": "use_cases",
            "heading": "Real-World Use Cases",
            "goal": "Show practical applications",
            "target_words": 150
        }
    ],
    "estimated_total_words": 500
}

OutlineSchema.model_validate(valid_outline)

