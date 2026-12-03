import { MVSData } from 'molstar/lib/commonjs/extensions/mvs/mvs-data';

const builder = MVSData.createBuilder();
const structure1 = builder
    .download({ url: 'https://files.wwpdb.org/download/2e2n.cif' })
    .parse({ format: 'mmcif' })
    .modelStructure({});

structure1
    .component({ selector: { label_asym_id: 'A' } })
    .representation({ type: 'cartoon' })
    .color({ color: '#dddddd' });

const structure2 = builder
    .download({ url: 'https://files.wwpdb.org/download/2e2o.cif' })
    .parse({ format: 'mmcif' })
    .modelStructure({})
    .transform({
        rotation: [
            0.291445, 0.949818, 0.113601,
            -0.479952, 0.042465, 0.876266,
            0.827469, -0.309906, 0.468243,
        ],
        translation: [2.237313, 17.994696, -4.031342],
    });

structure2
    .component({ selector: { label_asym_id: 'A' } })
    .representation({ type: 'cartoon' })
    .color({ color: '#4fc64f' });
structure2
    .component({ selector: { label_asym_id: 'B' } })
    .representation({ type: 'ball_and_stick' })
    .color({ color: '#4fc64f' })
    .color({ color: 'red', selector: { type_symbol: 'O' } });

structure1
    .component({
        selector: {
            label_asym_id: 'A', beg_label_seq_id: 1, end_label_seq_id: 50
        }
    })
    .label({ text: 'Apo-form' });
structure2
    .component({
        selector: {
            label_asym_id: 'A', beg_label_seq_id: 201, end_label_seq_id: 250
        }
    })
    .label({ text: 'Glucose-binding form' });

builder.camera({
    position: [-4.449025, 31.275798, 17.857061],
    target: [49.825582, -1.340038, 26.471059],
    up: [-0.068663, -0.098933, 0.992722],
});

const mvsj = MVSData.toMVSJ(builder.getState(), 2);
console.log(mvsj);