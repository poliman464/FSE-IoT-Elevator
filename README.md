# FSE-IoT-elevator
Simulated elevator using an ESP32-C3 that communicates via MQTT with an Adafruit IO dashboard

<img width="886" height="530" alt="image" src="https://github.com/user-attachments/assets/13d5f0af-e281-46d3-ace8-25b2bc995078" />

<sub><i>Circuit diagram on Wokwi</i></sub>

<img width="1415" height="407" alt="image" src="https://github.com/user-attachments/assets/93f9bee7-2637-4057-9c89-db7968356a3b" />

<sub><i>Adafruit IO's dashboard</i></sub>

### Important note before reading

  This was a final project for a college subject. The general idea was to create a hardware-based system programmed with MicroPython
that could communicate via MQTT to any dashboard. We chose Adafruit IO's dashboard because it's easy to work with. 
  The MQTT settings were provided by default by the teaching staff so we only had to adapt them to our project's own needs 
and then code the rest of the project's functionality.
  Finally, for security reasons, we stripped out our Adafruit IO username and key.

## How does it work?

  Sliders represent the elevator's limit switches (we should have used common switches, I know...). It's always checking where it is. 
  Then, when a floor is requested from the dashboard it checks whether it's at the same floor or not, if so it does nothing, if not
  it starts moving the motor verifying every 10 steps if it has reached the floor or if an error or maintenance order is requested.
  It also uses a FIFO queue to manage multiple floor requests. 

### Errors and reports

  - It has a limited number of attempts to reach the requested floor, if it reaches the limit then it sends an error message.
  - It checks for error or maintenance requests while moving and while idle as well.
  - Before processing a request, it checks if the elevator is placed correctly at a floor, if not it sends an error message.
  - It checks the number of active sliders. If more than one is active at the same time it sends an error message.
  - It checks if, at start, there is no slider active (it means the elevator doesn't know where it is) if so it sends an error message. 

### Maintenance

  Once an error is detected the elevator will stop and sound an alarm until it's disabled. To disable it you must "send" it to maintenance.
  Once in that state, the elevator won't take any other requests until an operator sends it back to normal. When sent to normal it will "restart" 
  itself by returning to the ground floor (floor 0) so it can continue with its job.

## How to use

  First of all, make sure there's a single slider on before requesting any floor (I recommend doing it while it connects to WiFi). Then request a floor from the 
  dashboard and manually turn off and on the sliders to simulate the movement. If you want to trigger any error you now know how to do so.

  Here's the link to the [Wokwi simulation](https://wokwi.com/projects/482070779978656769), have fun!
