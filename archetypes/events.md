---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
draft: true
summary: ""
schema:
  type: Event
event:
  start: "2027-01-01T19:00:00-08:00"
  venue: "Venue"
  location: "City"
---
