import { useState } from 'react';
import { formatRID } from '../utils/grammar.js';

export default function VerticalStrataExplorer({ building, onClose, onHighlightClass }) {
  const [selectedClass, setSelectedClass] = useState(null);

  if (!building) return null;

  const id = (cls, building_seq = building.bld_seq) => formatRID(building.parent_ulpin || '', building_seq, cls, '00001');
  // Legal basis: backend/data/reference/statutes.yaml. "Assumed" means that we found no law for it.
  const strataLayers = [
    {
      cls: 'A',
      name: 'Airspace above the building',
      z_min: building.height,
      z_max: building.height + 25,
      color: '#a6a6a6',
      rid: id('A'),
      legalBasis: 'Assumed. Height limits restrict building; they do not create ownership of air.',
      desc: 'Space above the roof.'
    },
    {
      cls: 'U',
      name: 'Units: flats, shops, offices',
      z_min: 14,
      z_max: building.height,
      color: '#bdbdbd',
      rid: id('U'),
      legalBasis: 'Apartment Acts of the states.',
      desc: 'Each unit is a solid of its own.'
    },
    {
      cls: 'C',
      name: 'Common areas',
      z_min: 0,
      z_max: building.height,
      color: '#b0b0b0',
      rid: id('C'),
      legalBasis: 'Apartment Acts of the states: an undivided share for each unit.',
      desc: 'Stairs, lifts, corridors and lobbies.'
    },
    {
      cls: 'E',
      name: 'Elevated corridor',
      z_min: 12,
      z_max: 18,
      color: '#949494',
      rid: id('E', 'B0000'),
      legalBasis: 'Metro Railways (Construction of Works) Act 1978: right of user. A separate 3D title is assumed.',
      desc: 'A viaduct crossing the parcel.'
    },
    {
      cls: 'B',
      name: 'Building envelope',
      z_min: 0,
      z_max: building.height,
      color: '#e5e5e5',
      rid: building.canonical_rid || id('B'),
      legalBasis: 'Building plan. Not verified by us.',
      desc: 'Everything between the lowest floor and the roof.'
    },
    {
      cls: 'S',
      name: 'Column of the land parcel',
      z_min: -15,
      z_max: 0,
      color: '#919191',
      rid: id('S', 'B0000'),
      legalBasis: 'Land record of the state. Not verified by us.',
      desc: 'The outline of the parcel, continued downwards.'
    },
    {
      cls: 'P',
      name: 'Basement parking',
      z_min: -10,
      z_max: 0,
      color: '#717171',
      rid: id('P'),
      legalBasis: 'Limited common area under the apartment Acts. Not verified by us.',
      desc: 'Parking bays and machine rooms.'
    },
    {
      cls: 'I',
      name: 'Pipes, cables and drains',
      z_min: -3.5,
      z_max: -1.0,
      color: '#b0b0b0',
      rid: id('I', 'B0000'),
      legalBasis: 'Right to place lines (Telegraph Act 1885, repeal passed). Not verified by us.',
      desc: 'Lines below the parcel.'
    },
    {
      cls: 'T',
      name: 'Metro tunnel',
      z_min: -28,
      z_max: -16,
      color: '#ef4444',
      rid: id('T', 'B0000'),
      legalBasis: 'Metro Railways (Construction of Works) Act 1978: right of user. A separate 3D title is assumed.',
      desc: 'A tunnel below the parcel.'
    }
  ];

  return (
    <div className="modal-backdrop anim-fade-in" onClick={onClose}>
      <div className="modal-container glass anim-scale-up" onClick={e => e.stopPropagation()} style={{ maxWidth: '860px', width: '92vw' }}>
        <div className="modal-header">
          <div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
              <span className="badge badge-draft">ILLUSTRATION, NOT A SURVEY</span>
            </div>
            <h2 style={{ margin: '6px 0 0 0', fontSize: '18px' }}>
              What can lie above and below a parcel
            </h2>
          </div>
          <button className="btn-icon" onClick={onClose} title="Close">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"/>
              <line x1="6" y1="6" x2="18" y2="18"/>
            </svg>
          </button>
        </div>

        <div style={{ margin: '12px 0', fontSize: '12px', color: 'var(--text-secondary)' }}>
          Typical layers, from <strong>+{(building.height + 25).toFixed(0)} m</strong> down to <strong>-30 m</strong>. Only the building height comes from this record; the other layers are examples.
        </div>

        {/* Vertical Column Stack */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', maxHeight: '420px', overflowY: 'auto', paddingRight: '4px' }}>
          {strataLayers.map(layer => (
            <div
              key={layer.cls}
              className={`card ${selectedClass === layer.cls ? 'card--active' : ''}`}
              style={{
                borderLeft: `4px solid ${layer.color}`,
                background: selectedClass === layer.cls ? 'rgba(229, 229, 229, 0.08)' : 'rgba(255, 255, 255, 0.02)',
                cursor: 'pointer',
                padding: '10px 14px'
              }}
              onClick={() => {
                setSelectedClass(layer.cls);
                onHighlightClass?.(layer.cls);
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                  <span
                    style={{
                      display: 'inline-block',
                      width: '24px',
                      height: '24px',
                      lineHeight: '24px',
                      textAlign: 'center',
                      borderRadius: '4px',
                      background: layer.color,
                      color: '#000',
                      fontWeight: 700,
                      fontSize: '12px'
                    }}
                  >
                    {layer.cls}
                  </span>
                  <div>
                    <div style={{ fontWeight: 600, fontSize: '13px' }}>{layer.name}</div>
                    <div className="mono" style={{ fontSize: '10px', color: 'var(--text-secondary)' }}>{layer.rid}</div>
                  </div>
                </div>

                <div style={{ textAlign: 'right' }}>
                  <span className="mono" style={{ fontSize: '11px', fontWeight: 600, color: layer.color }}>
                    z: {layer.z_min > 0 ? `+${layer.z_min}m` : `${layer.z_min}m`} → {layer.z_max > 0 ? `+${layer.z_max}m` : `${layer.z_max}m`}
                  </span>
                </div>
              </div>

              <div style={{ fontSize: '11px', color: 'var(--text-secondary)', marginTop: '6px', lineHeight: 1.4 }}>
                {layer.desc}
              </div>

              <div style={{ fontSize: '10px', color: '#e5e5e5', marginTop: '4px' }}>
                <strong>Legal basis:</strong> {layer.legalBasis}
              </div>
            </div>
          ))}
        </div>

        <div className="modal-footer" style={{ marginTop: '16px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <span style={{ fontSize: '11px', color: 'var(--text-secondary)' }}>
            Checks for a real record run in the validation console.
          </span>
          <button className="btn" onClick={onClose}>Close Explorer</button>
        </div>
      </div>
    </div>
  );
}
