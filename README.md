# Himalayan landslides: which risky slopes are moving now?

Heavy monsoon rain sets off thousands of landslides in the Indian Himalayas. This project looks at the hills around Shimla and Solan in Himachal Pradesh. It will use machine learning to find risky slopes, radar data from the NISAR satellite to see which of them are moving, and building maps to see what lies below.

The project is being built one step at a time. Each step is a notebook that explains its own code.

| Step | What it does | Python skills | Status |
|---|---|---|---|
| [1. Open the landslides](step_1_open_the_landslides.ipynb) | Reads, measures and maps 3,176 landslides | Tables, filters, charts | Ready |
| [2. Clean the data](step_2_clean_the_data.ipynb) | Adds the landslides mapped in the field and tidies the labels | Text, functions, coordinates | Ready |
| [3. Measure the terrain](step_3_measure_the_terrain.ipynb) | Builds and tests a slope tool, then reads the slope at each landslide | Grids, testing code | Ready |
| [4. Compare with ordinary ground](step_4_compare_with_ordinary_ground.ipynb) | Finds what is special about landslide sites, and uncovers a bias in the satellite data | Loops, random samples | Ready |
| [5. Train a model](step_5_train_a_model.ipynb) | Trains a landslide model, and shows why a higher score can be worse | Machine learning | Ready |
| [6. Test it honestly](step_6_test_it_honestly.ipynb) | Finds where the model cannot be trusted, and tests it on whole areas it has never seen | Measuring accuracy | Ready |
| [7. Draw the landslide map](step_7_draw_the_landslide_map.ipynb) | Adds a better measurement and maps how prone each place is to landslides | Working with whole maps | Ready |
| [8. Find the NISAR data](step_8_find_the_nisar_data.ipynb) | Searches NASA's catalogue and picks unbroken chains of radar pairs | Web APIs, dates, `while` loops | Ready |
| 9. Measure the movement | Finds the landslide-prone slopes that are moving | Satellite radar data | Next |
| 10. Share it | Counts the buildings below and makes a web map | Web maps | Planned |

## Run it

**In your browser, with nothing to install:** open [Google Colab](https://colab.research.google.com), choose **File > Open notebook > GitHub**, enter `Dkashkush/GIS` and pick the step you want.

**On your own computer:** run these two lines in a terminal, then open the notebook.

```
pip install geopandas matplotlib rasterio scikit-learn requests jupyterlab
jupyter lab
```

## Data

Landslides: Ali P. Yunus and Jiyadh Thanveer (2024), [doi.org/10.5281/zenodo.10492992](https://doi.org/10.5281/zenodo.10492992), CC BY 4.0. The notebooks download it for you. `landslides_clean.csv` is the cleaned version made in step 2, `training_points.csv` is the table made in step 4, and `landslide_map.tif` is the map made in step 7.

Radar: `nisar_catalogue.geojson` is a copy of the NISAR catalogue of the Alaska Satellite Facility (ASF DAAC), saved on 25 December 2026. `nisar_pairs.csv` lists the files chosen in step 8. NISAR is a joint mission of NASA and ISRO.

Elevation: `elevation.tif` is cut from the Copernicus 30 m elevation model by `make_elevation.py`. It was produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.

## This is a study, not a warning system

Do not use it to decide whether a place is safe.
