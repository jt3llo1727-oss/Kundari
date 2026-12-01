import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {imagePresets3310,tableSize3310} from '../public/unified3310.js';
test('table dimensions are bounded and integral',()=>{assert.deepEqual(tableSize3310(50,1),{rows:12,cols:2});assert.deepEqual(tableSize3310(4.3,5.8),{rows:4,cols:6});assert.deepEqual(tableSize3310(undefined,''),{rows:3,cols:3});});
test('image preset defaults and monochrome preserve source',()=>{assert.equal(imagePresets3310.original.brightness,100);assert.equal(imagePresets3310.original.grayscale,0);assert.equal(imagePresets3310.mono.grayscale,100);assert.equal(Object.keys(imagePresets3310).length,5);});
test('unified controls integrated in cache and app',()=>{const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');const sw=readFileSync(new URL('../public/sw.js',import.meta.url),'utf8');assert.match(app,/unifyDialog3310\(modal\)/);assert.match(app,/tableControls3310\(f\)/);assert.match(app,/imageControls3310\(f,preview\)/);assert.match(sw,/unified3310\.js/);});
