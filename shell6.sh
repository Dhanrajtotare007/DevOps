#!/bin/bash

echo "===== DATE =====" > ~/system_info.log
date >> ~/system_info.log

echo "===== LOGGED-IN USERS =====" >> ~/system_info.log
w >> ~/system_info.log

echo "===== RUNNING PROCESSES =====" >> ~/system_info.log
ps -ef >> ~/system_info.log