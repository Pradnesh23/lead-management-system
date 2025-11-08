// Remove circular import and properly define the component type
import * as React from 'react';
import type { AddLeadModalProps } from './AddLeadModal';

declare const AddLeadModal: React.ComponentType<AddLeadModalProps>;

export type { AddLeadModalProps };
export default AddLeadModal;