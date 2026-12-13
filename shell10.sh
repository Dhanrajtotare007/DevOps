#!/bin/bash

USERNAME=$1

if [ -z "$USERNAME" ]
then
    echo "Please provide username"
    echo "EXAMPLE: ./shell10.sh dhanraj"
    exit 1
fi

# Create user with home directory and Bash shell
useradd -m -s /bin/bash "$USERNAME" || exit 1

# Add user to sudo group
usermod -aG sudo "$USERNAME" || exit 1

echo "User $USERNAME created successfully"
echo "Home directory created: /home/$USERNAME"
echo "User added to sudo group"