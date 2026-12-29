#program:Final project part one --> draw.py
# partner 1: Anushka Nijhawan(301640080) 
# partner 2: Jasmine Mahli (301639237)
#date: November 22 2025


import cmpt120image
cmpt120image.init()


# Note: delete all `return False` lines as you complete each function!
def recolor_image(img, color):
  new_img=[]
  for row in img:
    new_row=[]
    for pixel in row:
      if pixel==[255,255,255]:
        new_row.append(pixel)
      else:
        new_row.append(color)
    new_img.append(new_row)
  return new_img

def minify(img):
  height = len(img)
  width = len(img[0])
  new_img= []
  for r in range(0, height, 2):
    new_row =[]
    for c in range (0, width, 2):
      p1 = img[r][c]
      p2 = img[r][c+1]
      p3 = img[r+1][c]
      p4 = img[r+1][c+1]
      red= (p1[0] + p2[0] + p3[0] + p4[0])//4
      green= (p1[1] + p2[1] + p3[1] + p4[1])//4
      blue= (p1[2] + p2[2] + p3[2] + p4[2])//4
      avg_pixel= [red, green, blue]
      new_row.append(avg_pixel)   #append adds items
    new_img.append(new_row)
  return new_img


def mirror(img):
  return[list(reversed(row))for row in img]
  
def draw_item(canvas, item, row, col):
  item_h= len(item)
  item_w= len(item[0])
  for a in range(item_h):
    for b in range (item_w):
      pixel= item [a][b]
      if pixel != [255, 255, 255]:
        canvas[row + a][col + b] = pixel
  return
  
import random   #redo this one
def distribute_items(canvas, item, n):
  for q in range(n):
    max_row= len(canvas) - len(item)
    max_col= len(canvas[0]) - len(item[0])
    row= random.randint(0, max_row)
    col= random.randint(0, max_col)
    draw_item(canvas, item, row, col)