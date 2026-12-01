import test from 'node:test';import assert from 'node:assert/strict';import {strokeAppearance,readingProgress,readableText,excerpt,annotationFilter} from '../public/reader46.js';
test('legacy ink and bounded options',()=>{assert.deepEqual(strokeAppearance({kind:'highlight'}),{width:22,opacity:.32});assert.deepEqual(strokeAppearance({width:90,opacity:-3}),{width:40,opacity:.05});});
test('reading progress clamps page',()=>assert.deepEqual(readingProgress(12,10),{page:10,total:10,percent:100}));
test('PDF text line breaks',()=>assert.equal(readableText([{str:'Hola',hasEOL:true},{str:'mundo'}]),'Hola\nmundo'));
test('excerpt captures source page and bounds text',()=>{assert.equal(excerpt('  ',1,'a'),null);assert.equal(excerpt(' x ',4,'a',5).text,'x');assert.equal(excerpt('x'.repeat(13000),4,'a').text.length,12000);});
test('annotation query and current page',()=>assert.deepEqual(annotationFilter([{page:1,text:'ABC'},{page:2,text:'abc'}],2,'AbC',true),[{page:2,text:'abc'}]));
