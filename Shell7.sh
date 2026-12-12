#scenario:- you have linux server running on application the has 100 gb disk space and suddenly 
#log of application files started consuming a lot of space.
# if disck usage reaches more than 80%, you want to know about it befor the server runs out of space.
#solution create a bash script that checks disk usage


#!/bin/bash

# Set the disk usage limit
LIMIT=80

# Check disk usage of root filesystem
USAGE=$(df / | tail -1 | awk '{print $5}' | tr -d '%')

echo "Current disk usage is $USAGE%"

if [ "$USAGE" -ge "$LIMIT" ]
then
    echo "Warning! Disk usage is 80% or more"
else
    echo "Disk space is OK"
fi



