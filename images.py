from PIL import Image
import random

im_list = ["tree.jpg", "flowers.jpg", "mountain.jpg"]

def negative(img_name):
    # create file path
    img_file = f"static/{img_name}"
    # opens image at created file name
    im = Image.open(img_file)
    # creates the negative image
    negative_list = [(255-p[0], 255-p[1], 255-p[2]) for p in im.getdata()] 
    # puts data in negative image
    im.putdata(negative_list)
    
    # create file name to save to
    save_file = f"static/negative_{img_name}"
    # save image at new file name
    im.save(save_file)
    # return new negative file name
    print(save_file)
    return save_file

def get_random():
    # gets image name
    img_name = random.choice(im_list)
    # gets negative image file path
    neg_img = negative(img_name)
    # return new negative file name
    print(neg_img)
    return neg_img
