import folium

# Create map centered on your exact home location
m = folium.Map(location=[32.076263, 24.000362], zoom_start=17)

# Add marker
folium.Marker(
    location=[32.076263, 24.000362],
    popup="My Location - Tobruk",
    tooltip="Yamin Ali",
    icon=folium.Icon(color="red", icon="home")
).add_to(m)

# Save map
m.save("home_location_tobruk.html")

print("Map created! Open home_location_tobruk.html")

m