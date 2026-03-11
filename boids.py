import pygame
import random
import numpy as np
import time
pygame.init()
pygame.font.init()

stats_font=pygame.font.Font(None,26)



winW=500
winH=500
bg_colour=(237, 221, 237)
padX=20
padY=20
pad_colour=(208, 178, 214)
centre=(winW/2,winH/2)
window=pygame.display.set_mode((winW,winH))
pygame.display.set_caption("boids simulation")

class boid:
    def __init__(self,x=centre[0],y=centre[0],l=40 ,h=30, angle=random.random()*2*np.pi, #l= length in x axis
                 colour=(random.randint(0,255),random.randint(0,255),random.randint(0,255))
                 ,show=True):
        self.x=x
        self.y=y
        self.l=l
        self.h=h

        self.vel=(0,0)
        self.acc=(0,0)
        self.mass=1

        self.angle=angle #angle in radians, 0 = pointing right, increases turns CW
        self.rotation_matrix=[np.cos(self.angle),-np.sin(self.angle),
                              np.sin(self.angle),np.cos(self.angle)]

        self.colour=colour

        #vertices definition of triangle untranslated
        self.OGverts=[(-self.l/3,-self.h/2), #top left
                      (-self.l/3,self.h/2),#bottom left
                      (2*self.l/3,0)]#right
        #rotated verts
        self.rot_verts=[vert for vert in self.OGverts]
        #transformed and rotated vertices
        self.verts=[(vert[0]+self.x,vert[1]+self.y) for vert in self.rot_verts]
                      
        
    def run(self,window,dt=1/60):
        self.angle+=dt
        self.rotate_and_translate_verts()
        self.draw(window)


    def draw(self,window):
        pygame.draw.polygon(window, self.colour,self.verts)

    def rotate_and_translate_verts(self):
        self.update_rotation_matrix()
        self.rot_verts=self.transform_vertices(self.OGverts,self.rotation_matrix)
        self.verts=[(vert[0]+self.x,vert[1]+self.y) for vert in self.rot_verts]

    def update_rotation_matrix(self):
        self.rotation_matrix=[np.cos(self.angle),-np.sin(self.angle),
                              np.sin(self.angle),np.cos(self.angle)]

    def transform_vertices(self,vertices,matrix):
        return [self.matxvec(matrix,vert) for vert in vertices]


    def matxvec(self,mat,vec):
        image_x=mat[0]*vec[0]+mat[1]*vec[1]
        image_y=mat[2]*vec[0]+mat[3]*vec[1]

        return (image_x,image_y)






test_boid=boid()

time1=0
fps=60
dt=1/fps
time2=dt
elapsed_time=0
count=0 
stats=f"FPS: {fps}"
stats_text=stats_font.render(stats,True,(15, 15, 15),(186, 205, 224))
stats_rect=stats_text.get_rect()
stats_rect.center=(45,10)

run= True

while run:
    time2=time.time()
    dt=time2-time1
    elapsed_time+=dt
    count+=1
    if dt>0:
       fps=1/dt
       if count%1000==0:
        stats=f"FPS: {fps:.1f}"
        stats_text=stats_font.render(stats,True,(15, 15, 15),(186, 205, 224))
        stats_rect=stats_text.get_rect()
        stats_rect.center=(45,10)
    #print(fps)
    time1=time2
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False

    window.fill(bg_colour)
    pygame.draw.rect(window,(208, 178, 214),[padX,padY,winW-padX*2,winH-padY*2])
    


    test_boid.run(window,dt)
    window.blit(stats_text,stats_rect)
    pygame.display.flip()
    

pygame.quit()
