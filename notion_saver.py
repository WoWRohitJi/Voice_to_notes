from notion_client import Client
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Initialize Notion client
notion = Client(auth=os.getenv("NOTION_API_KEY"))


def save_note_to_notion(text: str) -> str:
    """
    Saves the transcribed voice note to the Notion database.
    """
    database_id = os.getenv("NOTION_DATABASE_ID")

    # Create a page in the specified database
    response = notion.pages.create(
        parent={"database_id": database_id},
        properties={
            "Title": {
                "title": [
                    {
                        "type": "text",
                        "text": {"content": "Voice Note"}
                    }
                ]
            }
        },
        children=[
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {"content": text}
                        }
                    ]
                }
            }
        ]
    )

    return response["id"]  # or return "Voice Note" if you just want confirmation
