def role_match(title, keywords):
    return any(keyword in title.lower() for keyword in keywords)

def location_match(location, locations):
    return any(loc in location.lower() for loc in locations)