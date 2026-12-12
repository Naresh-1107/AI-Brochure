import re
import requests
from scraper import scrape_website
from brochure import generate_brochure


def save_as_markdown(company_name: str, brochure_text: str) -> str:
    """Bonus feature: Saves the generated brochure to a clean .md file."""
    safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", company_name.strip())[:40] or "company"
    filename = f"{safe_name}_brochure.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# {company_name} — Company Brochure\n\n")
        f.write(brochure_text + "\n")
    return filename


def main():
    print("========================================")
    print("       AI COMPANY BROCHURE GENERATOR")
    print("========================================\n")

    url = input("Enter company website:\n").strip()
    tone = input("\nEnter brochure tone [default: Professional & Corporate]:\n").strip()
    if not tone:
        tone = "Professional & Corporate"

    try:
        print("\nExtracting website information...")
        company_name, content = scrape_website(url)
        print("\nWebsite extraction completed!")

        print("\nGenerating company brochure...\n")
        brochure = generate_brochure(company_name, content, tone=tone)

        print("========================================")
        print("          GENERATED BROCHURE")
        print("========================================\n")
        print(brochure)
        print("\n========================================")

        save_choice = input("\nSave brochure as Markdown file? (y/n): ").strip().lower()
        if save_choice == "y":
            saved_file = save_as_markdown(company_name, brochure)
            print(f"Saved successfully to: {saved_file}")

    except ValueError as err:
        print(f"\nValidation Error: {err}")
    except requests.RequestException as err:
        print(f"\nNetwork/HTTP Error: {err}")
    except Exception as err:
        print(f"\nApplication Error: {err}")


if __name__ == "__main__":
    main()