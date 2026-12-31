# FoodSaver AI

Building AI course project

## Summary

FoodSaver AI is a mobile app that reduces household food waste by analyzing a photo of your fridge, detecting items near their expiry date, and suggesting recipes to use them up before they spoil. (238 characters)

## Background

Globally, about one third of all food produced is wasted, costing households money and creating serious environmental harm. Most of this waste happens at home, where people simply forget what they have bought until it has gone bad. I chose this problem because I see it every day in my own kitchen, and it is both common and solvable with technology that already exists.

## Data and AI techniques

The project depends on three main data sources: images of fridge contents, product barcodes, and open expiry date databases. For AI techniques, it uses:
- Convolutional neural networks (CNN) for image classification and object detection
- The YOLO model for detecting food items in photos
- A recommendation engine that matches expiring items with recipes
- Optical character recognition (OCR) for reading expiry dates and barcodes from labels

## How is it used

The user opens the app, takes a photo of their fridge, and the app automatically detects the items, estimates which ones are close to their expiry date, and shows a list of recipe suggestions using those ingredients. The user can also add items manually by scanning the barcode. It is used in a normal home environment and requires no extra hardware beyond a smartphone camera.

## Challenges

It is difficult to judge the real freshness of fruit and vegetables from a photo alone, and barcodes are not always visible or readable. The app does not solve the problem of food wasted by restaurants or supermarkets, and it cannot know the expiry date if the package label is damaged or missing. Privacy is also a consideration, since users photograph a personal space.

## What next

The project could grow by integrating with supermarket loyalty apps and online grocery shopping, partnering with smart fridge manufacturers, and adding a shared household feature so an entire family can track one fridge together. With enough users, it could build a recommendation system that learns regional eating habits.

## Acknowledgments

This project uses the open source YOLO object detection model by Ultralytics, inspired by public food waste datasets and the Elements of AI Building AI course.
