#!/bin/bash
## script for user without home directory
USERNAME=$1

if [ -z "$USERNAME" ]
then
    echo "Please provide username"
    echo "EXAMPLE: ./create_user.sh dhanraj"
    exit 1
fi

useradd "$USERNAME"
usermod -aG sudo "$USERNAME"

echo "User $USERNAME created successfully"
echo "User added to sudo group"