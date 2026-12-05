from src.analyzer import analyze_image
from src.schemas import AdMetadata
from dotenv import load_dotenv

def main():
    load_dotenv()
    ad_metadata = AdMetadata(
        filename= 'dummy_beauty_001.png',
        industry= 'Beauty',
        brand= 'Lumera',
        days_running='7'
    )
    analyze_image('data/images/dummy_beauty_001.png', ad_metadata)


if __name__ == "__main__":
    main()
