#87th github project --> Country Info
print('----------Country Info----------')
import requests


def get_country(name):
    url = f"https://countries.dev/name/{name}"
    params = {
        "fields": "name,capital,region,subregion,population,area,currencies,languages,flags,flag"
    }
    response = requests.get(url, params=params, timeout=5)

    if response.status_code == 404:
        return None

    response.raise_for_status()
    data = response.json()

    # countries.dev returns a list of matches for /name/{query}
    if isinstance(data, list) and data:
        return data[0]
    if isinstance(data, dict):
        return data
    return None


def show_info(data):
    name = data.get("name", "N/A")
    if isinstance(name, dict):
        name = name.get("common", "N/A")

    capital = data.get("capital", "N/A")
    if isinstance(capital, list):
        capital = ", ".join(capital)

    region = data.get("region", "N/A")
    subregion = data.get("subregion", "N/A")
    population = data.get("population", 0)
    area = data.get("area", 0)

    currencies_raw = data.get("currencies", [])
    currencies = []
    if isinstance(currencies_raw, dict):
        for code, info in currencies_raw.items():
            c_name = info.get("name", code) if isinstance(info, dict) else code
            currencies.append(f"{c_name} ({code})")
    elif isinstance(currencies_raw, list):
        for item in currencies_raw:
            if isinstance(item, dict):
                c_name = item.get("name", item.get("code", "?"))
                c_code = item.get("code", "")
                currencies.append(f"{c_name} ({c_code})" if c_code else c_name)
            else:
                currencies.append(str(item))

    languages_raw = data.get("languages", [])
    languages = []
    if isinstance(languages_raw, dict):
        languages = list(languages_raw.values())
    elif isinstance(languages_raw, list):
        for item in languages_raw:
            if isinstance(item, dict):
                languages.append(item.get("name", str(item)))
            else:
                languages.append(str(item))

    flag = data.get("flag")
    if not flag:
        flags = data.get("flags", {})
        if isinstance(flags, dict):
            flag = flags.get("png") or flags.get("svg")

    print(f"\n{name}")
    print(f"Capital:    {capital}")
    print(f"Region:     {region} - {subregion}")
    print(f"Population: {population:,}")
    print(f"Area:       {area:,} km2")
    print(f"Currencies: {', '.join(currencies) or 'N/A'}")
    print(f"Languages:  {', '.join(languages) or 'N/A'}")
    if flag:
        print(f"Flag:       {flag}")


def main():
    print("COUNTRY INFO")
    query = input("Country name (e.g., Japan, Brazil): ").strip()
    if not query:
        return

    try:
        data = get_country(query)
    except requests.exceptions.RequestException as e:
        print(f"Could not connect: {e}")
        return

    if not data:
        print(f"Country '{query}' not found.")
        return

    show_info(data)


main()