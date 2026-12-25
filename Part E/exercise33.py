#task33
settings = {"theme": "dark"}

print(settings.setdefault("theme", "light"))
print(settings.setdefault("font", "Arial"))

print(settings)

# Theme stayed dark bcz the theme key already existed.