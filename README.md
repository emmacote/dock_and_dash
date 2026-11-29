## Dock and Dash
#### by Emma Cote

An experimental attempt at building a better Docker dashboard.

Dock and Dash is an experimental dashboard for Docker. 
The goal is to give an overview of the artifacts that exist 

that are under the care of an installation's Docker daemon.

The current goal is to act as a tab separated display of the following artifact types...

* Images
* Containers (coming soon)
* Volumes (coming soon)
* Networks (coming soon)

### What won't be included
* Docker swarm features

### Other intended plans.
I would like to see this work as a D.O.O.D setup. ( Docker Outside of Docker )

This would mean that Dock and Dash would, itself, live in and be distributed in a Docker container.

But what I also anticipate it (eventually) meaning is that it will require a bind mount of the host Docker's daemon to operate.