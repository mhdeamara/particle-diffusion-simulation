Web VPython 3.2
scene.width = scene.height = 600  
scene.align = "left"
scene.background = color.white

H = 20    # The y coordinates of the lattice sites run from -H to H
W = 10    # The x coordinates of the lattice sites run from -W to W
N = 100    # number of particles 
R = 0.5   # particle radius
C=1.0*N/((2*W+1)*(2*H+2))  #Total CONCENTRATION 

KBT=1
E=0.2
Boltzmann = exp(-E/KBT)/(1+exp(-E/KBT))  # probabilty to be in interaction
print (Boltzmann)
t_tot = 1600                # Time 

############ Graphs ########################################
C_display1 = graph(align="right", title = 'CONCENTRATION vs. time ',x = 600,height = 400)
Ca1_graph = gcurve( graph = C_display1, color = color.red )
Ca2_graph = gcurve( graph = C_display1, color = color.green )
Ca3_graph = gcurve( graph = C_display1, color = color.blue )
Ca4_graph = gcurve( graph = C_display1, color = color.yellow )
Ca5_graph = gcurve( graph = C_display1, color = color.cyan )
Ca6_graph = gcurve( graph = C_display1, color = color.orange )
Ca7_graph = gcurve( graph = C_display1, color = color.black )
Ca8_graph = gcurve( graph = C_display1, color = color.purple )

##################  SYSTEM CREATION  ##############################

wall_particle_list = []   # a list that will contain the particles representing the walls
position_list = []  # listing the actual occupied positions
system_particle_list = [] # a list that will contain the system particles
b_wall_particle_list = []  # a list that will contain the particles representing the bottom wall


#############  wall particles creation  ###############
for y in range(-H - 1, H + 2,1):
     for x in range(-W - 1, W + 2,1):
          if x == -W - 1  or x == W + 1 or y == H + 1:     
               wall_particle = box(pos=vec(x, y, 0), color=color.blue, size=vec(0.5,0.5,0))
               wall_particle_list.append(wall_particle)
     for x in range(-W ,W + 1, 1):
          if  y == -H-1:
               b_wall_particle = box(pos=vec(x, y, 0), color=color.black, size=vec(0.9, 0.9, 0))
               b_wall_particle_list.append(b_wall_particle)
               


          

#############  system particle creation (several types of particles)  ###############

for i in range(N):         # creating particles
     placed = False        # the variable "placed" contains the information whether the particle i was already placed on the lattice or not.
                           # "placed" is a logical variable i.e. a variable that can get one of two values: True or False
     while not placed:     # a while loop is executed as long as the expression coming after the keyword "while" is true.
                              # the expression can be a condition (ex: t<1000), or a logical expression (an expression containing a logical variable)
                              # here the the loop will be executed as long as the value of "not placed" is true i.e. as long as the value of "placed" is false. 
                
                
                     
            randx = int(random()*2*W)-W  # ruffle a x position in order to check if it is free
            randy = int(random()*2*H+1)-H  # ruffle a y position in order to check if it is free
            if vec(randx, randy, 0) not in position_list: # checking whether the position is free and if free:
                    new_particle = sphere(pos=vec(0, 0, 0), color=color.red, radius=R)# creating particle
                    system_particle_list.append(new_particle)                                              # adding the particle to the list of system particles
                    placed = True                                                                      # updating the value of the variable "placed" in order to stop ruffling position for the particle i
            for particle in system_particle_list:
                position_list.append(particle.pos)                       
                
##################  TIME EVOLUTION  ##############################
sum = 0
t = 0
while t < t_tot:
     rate(1000)
     for p in system_particle_list:
         direction=[vec(1, 0, 0), vec(-1, 0, 0)]
         j = int(random()*2)
         dr=direction[j]
         ####  check collisions with walls and particles  ####
         for p1 in wall_particle_list:
              if p.pos.x + dr.x == p1.pos.x and p.pos.y + dr.y == p1.pos.y:  dr = vec(0,0,0)
         for p2 in system_particle_list:
              if p.pos.x + dr.x == p2.pos.x and p.pos.y + dr.y == p2.pos.y:  dr = vec(0,0,0)
         for p4 in system_particle_list:
              if p.pos.y + dr.y == -H:  dr = vec(0,1,0)
         for p5 in system_particle_list:
              if p.pos.y + dr.y == H:  dr = vec(0,-1,0)
         
         p.pos = p.pos + dr
         c = random(0,1)
         if (c <= Boltzmann): dr = vec(0,1,0) 
         else: dr = vec(0,-1,0)
         p.pos = p.pos + dr
          
          
              
          
          
          
    
               
###########   neighbors monitor    #########
         neighbors1 = 0
         neighbors2 = 0
         neighbors3 = 0
         neighbors4 = 0
         neighbors5 = 0
         neighbors6 = 0
         neighbors7 = 0
         neighbors8 = 0
         Ca1 = 0 # adsorbtion conc.
         Ca2 = 0
         Ca3 = 0
         Ca4 = 0
         Ca5 = 0
         Ca6 = 0
         Ca7 = 0
         Ca8 = 0
          
         for p1 in system_particle_list:
            if ((p1.pos.y>=-H)and(p1.pos.y<=-0.75*H)) : neighbors1 = neighbors1 + 1
         Ca1 = 1.0*neighbors1/(0.5*H*(2*W+1))
         Ca1_graph.plot(t,Ca1)
         sum1=0
         if(t>400):
            sum1=sum1+Ca1
            
            
         for p1 in system_particle_list:      
            if ((p1.pos.y>=-H*0.75)and(p1.pos.y<=-H*0.5)) : neighbors2 = neighbors2 + 1
         Ca2 = 1.0*neighbors2/(0.5*H*(2*W+1))
         Ca2_graph.plot(t,Ca2)
         sum2=0
         if(t>400):
            sum2=sum2+Ca2
            
            
         for p1 in system_particle_list:      
            if ((p1.pos.y>=-H*0.5)and(p1.pos.y<=-0.25*H)) : neighbors3 = neighbors3 + 1
         Ca3 = 1.0*neighbors3/(0.5*H*(2*W+1))
         Ca3_graph.plot(t,Ca3)
         sum3=0
         if(t>400):
            sum3=sum3+Ca3
            
            
         for p1 in system_particle_list:      
            if ((p1.pos.y>=-0.25*H)and(p1.pos.y<=0)) : neighbors4 = neighbors4 + 1       
         Ca4 = 1.0*neighbors4/(0.5*H*(2*W+1))
         Ca4_graph.plot(t,Ca4)
         sum4=0
         if(t>400):
            sum4=sum4+Ca4
            
            
         for p1 in system_particle_list:
            if ((p1.pos.y>=0)and(p1.pos.y<=0.25*H)) : neighbors5 = neighbors5 + 1
         Ca5 = 1.0*neighbors5/(0.5*H*(2*W+1))
         Ca5_graph.plot(t,Ca5)
         sum5=0
         if(t>400):
            sum5=sum5+Ca5
            
            
         for p1 in system_particle_list:
            if ((p1.pos.y>=0.25*H)and(p1.pos.y<=0.5*H)) : neighbors6 = neighbors6 + 1
         Ca6 = 1.0*neighbors6/(0.5*H*(2*W+1))
         Ca6_graph.plot(t,Ca6)
         sum6=0
         if(t>400):
            sum6=sum6+Ca6
            
            
         for p1 in system_particle_list:
            if ((p1.pos.y>=0.5*H)and(p1.pos.y<=0.75*H)) : neighbors7 = neighbors7 + 1
         Ca7 = 1.0*neighbors7/(0.5*H*(2*W+1))
         Ca7_graph.plot(t,Ca7)
         sum7=0
         if(t>400):
            sum7=sum7+Ca7 
            
            
         for p1 in system_particle_list:
            if ((p1.pos.y>=0.75*H)and(p1.pos.y<=H)) : neighbors8 = neighbors8 + 1
         Ca8 = 1.0*neighbors8/(0.5*H*(2*W+1))
         Ca8_graph.plot(t,Ca8)
         sum8=0
         if(t>400):
            sum8=sum8+Ca8
            
            
     t = t + 1
#print((sum1/(t_tot-400)),(sum2/(t_tot-400)),(sum3/(t_tot-400)),(sum4/(t_tot-400)))

print(sum1)
print(sum2)
print(sum3)
print(sum4)
print(sum5)
print(sum6)
print(sum7)
print(sum8)