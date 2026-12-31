# FoodSaver AI
An AI-powered mobile assistant that reduces household food waste by scanning your fridge, flagging items near their expiry date, and suggesting recipes to use them up before they spoil.
Building AI course project

## Summary

FoodSaver AI is a mobile app that reduces household food waste by analyzing a photo of your fridge, detecting items near their expiry date, and suggesting recipes to use them up before they spoil. It turns a daily chore into a simple, rewarding habit and helps households save money while cutting the environmental cost of wasted food.

## Background

Globally, about one third of all food produced is wasted, costing households billions and generating a major share of greenhouse gas emissions. Most of this waste happens at home, where people simply forget what they have bought until it has gone bad.

Key problems it addresses:
* **Silent spoilage** — items hidden at the back of the fridge expire unnoticed.
* **No plan for leftovers** — people do not know what to cook with the food that is about to go bad.
* **Weak habits** — without a reminder, using up food is easy to postpone until it is too late.

Personal motivation: I see this problem every day in my own kitchen, and it is both common and solvable with technology that already exists.

## How is it used?

The solution works through a lightweight mobile app built for everyday use:

* **Who it is for:** households, students, and anyone who wants to cut waste and food costs.
* **Core workflow:**
  1. **Scan** — the user points their phone camera at the fridge; the app detects items on the shelves.
  2. **Identify** — object detection (YOLO) and OCR read the labels and expiry dates of each item.
  3. **Flag** — items expiring soon are highlighted, and already-expired items are marked for disposal.
  4. **Suggest** — a recommendation engine matches expiring ingredients with simple recipes to use them up.
* **Offline-friendly:** the core detection runs on-device so the app works even with a weak connection, and users can add items manually by scanning a barcode.

## Data sources and AI methods

* **Data sources:**
  * Images of fridge contents and packaged food items.
  * Product barcodes, linked to an open product and expiry-date database.
  * Public food-waste and recipe datasets used to train the recommendation engine.
* **AI methods:**
  * **Object detection (YOLO):** a lightweight convolutional neural network detects food items in a fridge photo in real time.
  * **Optical character recognition (OCR):** Tesseract reads best-before dates and barcodes from package labels.
  * **Image classification (MobileNetV2 with transfer learning):** a compact model fine-tuned to recognize packaged goods on low-end phones.
  * **Recommender system:** matches expiring ingredients to recipes using a simple content-based model, prioritizing items closest to their expiry date.

| Component | Purpose |
| :--- | :--- |
| Fridge Scanner | Detects items in a photo and reads their expiry dates |
| Expiry Tracker | Flags items that are close to spoiling or already expired |
| Recipe Matcher | Suggests recipes that use the ingredients most at risk |
| Waste Insights | Shows household trends and how much waste was prevented |

## Demo

A simple runnable prototype is included as `demo.py`. It simulates a fridge scan and shows how expiring items are flagged and matched to recipes:

```
python demo.py
```

## Challenges

* **Freshness is hard to judge from a photo:** it is difficult to estimate the true condition of fruit and vegetables from an image alone.
* **Unreadable labels:** barcodes and expiry dates are often damaged, wrapped, or missing, so the app can only work with what is visible.
* **Scope:** the app does not solve waste produced by restaurants or supermarkets, and it cannot recover items whose labels are unreadable.
* **Privacy:** users photograph a personal space, so images must be processed on-device or handled with strict privacy controls.

## What next?

* **Supermarket integration:** connect with loyalty apps and online grocery shopping to sync purchases automatically.
* **Smart fridge partnership:** work with smart-fridge manufacturers to track contents continuously.
* **Shared households:** let an entire family track one fridge together and coordinate who eats what.
* **Regional learning:** with enough users, train the recommender to learn local eating habits and recipes.

## Acknowledgments

* Created as a final project for the **Building AI** course by the University of Helsinki and Reaktor/MinnaLearn.
* Uses the open-source **YOLO** object detection model by Ultralytics and **Tesseract** OCR.
* Inspired by public food-waste datasets and open recipe collections.
