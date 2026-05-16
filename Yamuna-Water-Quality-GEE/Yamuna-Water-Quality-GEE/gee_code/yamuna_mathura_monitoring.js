// Yamuna River Water Quality Monitoring using Sentinel-2 and GEE
// Study Area: Mathura District, Uttar Pradesh

var district = ee.FeatureCollection("FAO/GAUL/2015/level2")
  .filter(ee.Filter.eq("ADM0_NAME", "India"))
  .filter(ee.Filter.eq("ADM1_NAME", "Uttar Pradesh"))
  .filter(ee.Filter.eq("ADM2_NAME", "Mathura"));

Map.centerObject(district, 10);
Map.addLayer(district, {}, "Mathura Boundary");

// Sentinel-2 Surface Reflectance Image Collection
var s2 = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
  .filterBounds(district)
  .filterDate("2023-01-01", "2023-12-31")
  .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 20))
  .median()
  .divide(10000)
  .clip(district);
// True Color Composite
Map.addLayer(s2, {
  bands: ['B4', 'B3', 'B2'],
  min: 0,
  max: 0.3
}, 'Sentinel-2 True Color');

// NDWI for water extraction
var ndwi = s2.normalizedDifference(["B3", "B8"]).rename("NDWI");

Map.addLayer(ndwi, {
  min: -1,
  max: 1,
  palette: ["brown", "white", "blue"]
}, "NDWI");

// Water Mask
var waterMask = ndwi.gt(0);

Map.addLayer(waterMask.updateMask(waterMask), {
  palette: ["blue"]
}, "Extracted Water Body");

// NDTI for turbidity indication
var ndti = s2.normalizedDifference(["B4", "B3"]).rename("NDTI");

Map.addLayer(ndti.updateMask(waterMask), {
  min: -0.5,
  max: 0.5,
  palette: ["green", "yellow", "orange", "red"]
}, "NDTI Turbidity Hotspots");

// Pollution Intensity Classification
var pollution = ndti.expression(
  "(b('NDTI') < 0) ? 1" +
  ": (b('NDTI') < 0.15) ? 2" +
  ": 3"
).rename("Pollution_Class");

Map.addLayer(pollution.updateMask(waterMask), {
  min: 1,
  max: 3,
  palette: ["green", "yellow", "red"]
}, "Low Medium High Pollution Zones");

// Export pollution map
Export.image.toDrive({
  image: pollution,
  description: "Yamuna_Mathura_Pollution_Map",
  scale: 10,
  region: district.geometry(),
  maxPixels: 1e13
});