def make_route(city, date):
    if not city.strip() or not date.strip():
        raise ValueError("City and date are required")
    return {"city": city.strip(), "date": date.strip()}


if __name__ == "__main__":
    print(make_route(input("City: "), input("Date: ")))
