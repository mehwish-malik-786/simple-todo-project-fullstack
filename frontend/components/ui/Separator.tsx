// components/ui/Separator.tsx
import * as React from 'react';

interface SeparatorProps extends React.HTMLAttributes<HTMLDivElement> {
  orientation?: 'horizontal' | 'vertical';
  decorative?: boolean;
}

const Separator = React.forwardRef<HTMLDivElement, SeparatorProps>(
  ({ className, orientation = 'horizontal', decorative = true, ...props }, ref) => {
    return (
      <div
        ref={ref}
        aria-hidden={!decorative}
        role={decorative ? undefined : 'separator'}
        className={`shrink-0 bg-border ${
          orientation === 'horizontal' ? 'h-[1px] w-full' : 'h-full w-[1px]'
        } ${className || ''}`}
        {...props}
      />
    );
  }
);
Separator.displayName = 'Separator';

export { Separator };