function run(a){ObjC.import('Foundation'); const s=$.NSString.stringWithContentsOfFileEncodingError(a[0],4,null).js; try{new Function(s);return 'script parses'}catch(e){return 'BROKEN: '+e.message}}
