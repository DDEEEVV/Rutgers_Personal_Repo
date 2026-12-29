# Fintech course navigator

[Analysis](study.py) · [Tests](test_study.py) · [Original work](FinTech_and_Me.md)

Locate notebook, Python and SQL practice material by module in the original course archive.

## What the results show

The Python and Pandas module contains 67 notebooks and 46 Python files. Navigate the original instructional material using the [module index](MODULES.md).

## Explore the results

Open `docs/index.html` in a browser after cloning. Choose a metric, filter rows by label and export the displayed data as CSV. The report works offline.

To rebuild the report and run its tests from this directory, use Python 3.10+ with the standard library.

```sh
python3 study.py
python3 -m unittest -v test_study
```

## Method and limits

Count source files by module, excluding hidden files and generated caches. A solved and unsolved copy count separately. See the linked module index for navigation.

**Data source** — 01-Lesson-Plans in the Rutgers course archive. Counts describe files, including instructor material and student exercises.

## Project history

This analysis extends the original coursework. The tests cover the new analysis and its documented fixtures. Legacy notebooks and integrations may require their original environment.

<details>
<summary>Original project notes and credits</summary>

# This is my personal repository, it is the first thing that I have created when I started the FinTech boot camp . 

>
*March 30, 2022* 
>It has been almost a month since when I started the course and I have learned a lot. I love everything about the FinTech boot camp, and my instructor is great!
It is a fast environment and I have to be very very focussed, I am trying my best I hope this will lead me to a good job in Data Analysis. 
>
*April 11, 2022* 
>Two weeks after Pandas Library and the material that I have learned so far has been fascinating. The power of APIs have shocked me and at the same time have made me love the industry even more.
The fact that I have been using and understanding APIs is awesome. Isn't it amazing, having this very powerful tool in the palm of your hand has glued me to my work station.
This week we are working and learning PyViz. PyViz is a coordinated effort to make data visualization in Python easier to use, learn and more powerful. PyViz consists of a set of open-source Python packages to work effortlessly with both small and large datasets right in the web browsers.
Check this out yourself to understand how powerful PyViz is: [learn more](https://hvplot.holoviz.org/index.html)

>
Here is a picture of my workstation:
>![working/studying/entertaining from home](Resources/home.JPG)

</details>
