// The tour of the Domestic Help Abuse Map: one step per control, in the order
// a reader meets them. Engine: tour.js, the same file in every GIS for Equity
// app. Steps set their own scene through window.APP, so Back and Next work in
// any order.
(function(){
'use strict';

var STEPS = [
  {at:'#map', say:'Each dot is one report of abuse of a migrant domestic worker, colored by its most severe type. Reports from the last 12 months are bright; older ones fade.',
    act:function(){ APP.reset(); }},
  {at:'#play', say:'Play runs month by month, 1999 to 2014. A ring flashes where a report lands. Quiet months go by twice as fast.'},
  {at:'#speed', say:'Change the speed: 1, 2, 4 or half speed.'},
  {at:'#slider', say:'Drag to any month.'},
  {at:'#mode', say:'Show everything up to the date, or the last 12 months only.'},
  {at:'#chart', say:'Reports per month, by type. Click a month to go there.'},
  {at:'#details', say:'Point at a dot for its report. Click to keep it here, with its news sources, a link to share, and every other report from the same place. Here, Riyadh, 2007.',
    act:function(){ APP.report(154); }},
  {at:'#view', say:'Zoom to the Gulf, Kuwait, Lebanon, the UAE or Saudi Arabia.',
    act:function(){ APP.reset(); }},
  {at:'#legend', say:'The legend is also the layer list: tap a type of abuse to show or hide it.'},
  {at:'#ctry', say:'Each country\'s share of the reports against its share of population, as the 2014 Kuwait Mapping Meetup map compared them.'},
  {at:'#q', say:'Search titles, places and descriptions.'},
  {at:'#aboutBtn', say:'Where the reports come from, and how to read them.'}
];

function start(){ Tour.start(STEPS, {seen:'dha-tour-seen', done:function(){ APP.reset(); }}); }
document.getElementById('tourBtn').addEventListener('click', start);
})();
