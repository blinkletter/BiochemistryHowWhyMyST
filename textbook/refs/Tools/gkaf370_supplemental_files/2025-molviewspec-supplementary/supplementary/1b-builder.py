import molviewspec as mvs

builder = mvs.create_builder()

structure = (builder
 .download(url='https://alphafold.ebi.ac.uk/files/AF-Q868N5-F1-model_v4.cif')
 .parse(format='mmcif')
 .model_structure()
 )
(structure
 .component(selector='all')
 .focus(direction=[-0.549278, 0.082181, -0.831588],
        up=[-0.087114, 0.984098, 0.154794])
 .representation(type='cartoon')
 .color_from_uri(uri='./confidence-Q868N5.cif', format='cif',
                 schema='residue', category_name='confidence',
                 field_name='color')
 )

builder.save_state(destination='1b.mvsj', indent=2)

with zipfile.ZipFile('1b.mvsx', mode='w') as z:
    z.write('1b.mvsj', arcname='index.mvsj')
    z.write('confidence-Q868N5.cif', arcname='confidence-Q868N5.cif')
