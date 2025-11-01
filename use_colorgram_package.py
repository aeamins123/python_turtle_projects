import colorgram
# Extract 6 colors from an image.
colors = colorgram.extract('image1.jpg', 6)


first_color = colors[0]
print(first_color)