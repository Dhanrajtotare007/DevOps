#!/bin/bash

# Define the service name
SERVICE="nginx"

# Check whether the service is running
if systemctl is-active --quiet "$SERVICE"
then
    echo "$SERVICE is running"
else
    echo "$SERVICE is not running"
    echo "Starting $SERVICE..."

    # Attempt to start the service
    if systemctl start "$SERVICE"
    then
        echo "$SERVICE started successfully"
    else
        echo "Failed to start $SERVICE"
        exit 1
    fi
fi
fi