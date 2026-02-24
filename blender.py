#
# ce script est automatiquement répété à chaque pas de simulation
#
# Déclarations et constants
from bge import logic as game
from pyDhd import *
from time import time
import numpy as np 

#import monfichier

#monfichier.fonction()
#monfichier.variable
sizeFactor = 20

def ressorteur_amortisseur(pos_handle, pos_proxy, vel_handle, vel_proxy,mass):
    

    
    f_pos_x = -k*(pos_handle['x']-pos_proxy['x'])
    f_pos_y = -k*(pos_handle['y']-pos_proxy['y'])
    f_pos_z = -k*(pos_handle['z']-pos_proxy['z'])
    
    f_vel_x = -c*(vel_handle['x']-vel_proxy['x'])
    f_vel_y = -c*(vel_handle['y']-vel_proxy['y'])
    f_vel_z = -c*(vel_handle['z']-vel_proxy['z'])
    
    fx = f_pos_x + f_vel_x
    fy = f_pos_y + f_vel_y
    fz = f_pos_z + f_vel_z
    
    
    return fx,fy,fz


# on garde l'instant t de ce pas de simulation
game.t = game.t + [time() - game.t0]

# Accès aux objets de la scène de simulation
#
scene = game.getCurrentScene()
handle = scene.objects["Handle"]
cube = scene.objects["Cube"]
sphere = scene.objects["Sphere"]
proxy = scene.objects["Proxy"]



# Position, Vitesse, bouton Falcon
ret, vx,vy, vz = dhdGetLinearVelocity()
ret, px,py,pz = dhdGetPosition()
but0 = dhdGetButton(0)
but1 = dhdGetButton(1)
but2 = dhdGetButton(2)
but3 = dhdGetButton(3)

# Simulation ########################################################
# qq exemples:
# Force la position
handle.worldPosition = [sizeFactor*px,sizeFactor*py,sizeFactor*pz]
#print(sphere.worldPosition)
#
# Forcer la vitesse de l'objet:
#handle.worldLinearVelocity = [sizeFactor*vx,sizeFactor*vy,sizeFactor*vz]
#

mass = proxy.mass
alpha = 1
k = 1000
w = np.sqrt(k/mass)
c = 2*alpha*w*mass
pos_handle = {'x': handle.worldPosition[0], 'y':handle.worldPosition[1], 'z':handle.worldPosition[2]}
vel_handle = {'x':sizeFactor*vx, 'y':sizeFactor*vy, 'z':sizeFactor*vz}

pos_proxy = {'x': proxy.worldPosition[0], 'y':proxy.worldPosition[1], 'z':proxy.worldPosition[2]}
vel_proxy = {'x':proxy.worldLinearVelocity[0], 'y':proxy.worldLinearVelocity[1], 'z':proxy.worldLinearVelocity[2]}

fx,fy,fz = ressorteur_amortisseur(pos_handle, pos_proxy, vel_handle, vel_proxy, mass)
print(fx,fy,fz)
# Appliquer une force:
F =[-fx,-fy,-fz] # en Newton
proxy.applyForce(F)
#
# Envoie des effort à Falcon
#
dhdSetForce(fx/sizeFactor,fy/sizeFactor,fz/sizeFactor)

# Affichage à l'écan des valeurs ######################################
#
handle['pos_X'] = handle.worldPosition[0]
handle['pos_Y'] = handle.worldPosition[1]
handle['pos_Z'] = handle.worldPosition[2]
#
# on peut en ajouter par "Add Game Property"
#
#######################################################################
# On garde qq données
# il faut avoir créé les listes dans le script INIT
game.posx = game.posx + [px]
game.posy = game.posy + [py]
game.posz = game.posz + [pz]


