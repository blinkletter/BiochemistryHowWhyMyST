import { MVSData } from 'molstar/lib/commonjs/extensions/mvs/mvs-data';

const builder = MVSData.createBuilder();
const structure = builder
    .download({ url: 'https://alphafold.ebi.ac.uk/files/AF-Q868N5-F1-model_v4.cif' })
    .parse({ format: 'mmcif' })
    .modelStructure({});
const component = structure.component({ selector: 'all' });

component
    .focus({
        direction: [-0.549278, 0.082181, -0.831588],
        up: [-0.087114, 0.984098, 0.154794],
    });

component
    .representation({ type: 'cartoon' })
    .colorFromUri({ uri: './confidence-Q868N5.cif', format: 'cif', schema: 'residue', category_name: 'confidence', field_name: 'color' });

const mvsj = MVSData.toMVSJ(builder.getState(), 2);
console.log(mvsj);
