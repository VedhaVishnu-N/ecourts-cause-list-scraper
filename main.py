from datetime import datetime
from driver_utils import init_driver, wait_for_cause_table
from parser import extract_blocks
from output import save_json, save_pdf

def get_district_url(district_name):
    slug = district_name.strip().lower().replace(" ", "")
    base_url = f"https://{slug}.dcourts.gov.in/"
    cause_list_url = f"{base_url}cause-list-⁄-daily-board/"
    return base_url, cause_list_url

def main():

    district = input("Enter District Court Name: ").strip()
    base_url, cause_url = get_district_url(district)

    print(f"\n District Site: {base_url}")
    print(f" Cause List: {cause_url}\n")


    driver = init_driver()
    try:
        driver.get(cause_url)
        page_html = wait_for_cause_table(driver)
    finally:
        driver.quit()
        print(" Browser closed.")


    blocks = extract_blocks(page_html)
    if not blocks:
        print(" No data found. Check if the district site has updated URLs or structure.")
        return

    date_str = datetime.now().strftime("%Y-%m-%d")
    court_name = f"{district}_district_court_{date_str}".replace(" ", "_")

 
    save_json(blocks, court_name)
    save_pdf(blocks, court_name)

    print(f"\n Files saved as:")
    print(f"   {court_name}.pdf")
    print(f"   {court_name}.json")

if __name__ == "__main__":
    main()
