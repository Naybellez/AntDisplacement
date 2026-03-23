from PIL import Image

tree = "C:/Users/frogl/LecunBackup_repo/AntvisBackup/Tree.png"
nest = "C:/Users/frogl/Downloads/Box_out/N1/circ_aug/Nest.png"

images = [tree, nest]
for image in images:

    img = Image.open(image)
    img = img.convert("RGBA")
    data = img.getdata()

    newData = []
    name = image[-8:]
    print(name)

    for item in data:
        if item[0] == 255 and item[1] == 255 and item[2] == 255:
            newData.append((255,255,255,0))
        else:
            newData.append(item)
    img.putdata(newData)
    img.show()
    img.save(f"C:/Users/frogl/OneDrive/Desktop/plotting_tree/{name}", "PNG")