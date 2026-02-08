// components/ui/Dialog.tsx
import * as React from 'react';

interface DialogProps extends React.DialogHTMLAttributes<HTMLDialogElement> {
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
}

interface DialogContextProps {
  open: boolean;
  setOpen: (open: boolean) => void;
}

const DialogContext = React.createContext<DialogContextProps | undefined>(undefined);

const Dialog = ({ children, open, onOpenChange, ...props }: DialogProps) => {
  const [isOpen, setIsOpen] = React.useState(open || false);

  React.useEffect(() => {
    if (open !== undefined) {
      setIsOpen(open);
    }
  }, [open]);

  const setOpen = (newOpen: boolean) => {
    setIsOpen(newOpen);
    if (onOpenChange) {
      onOpenChange(newOpen);
    }
  };

  return (
    <DialogContext.Provider value={{ open: isOpen, setOpen }}>
      <dialog {...props} open={isOpen}>
        {children}
      </dialog>
    </DialogContext.Provider>
  );
};

interface DialogTriggerProps extends React.ComponentProps<'button'> {}

const DialogTrigger = ({ children, ...props }: DialogTriggerProps) => {
  const context = React.useContext(DialogContext);
  if (!context) {
    throw new Error('DialogTrigger must be used within a Dialog');
  }

  return (
    <button
      {...props}
      onClick={(e) => {
        props.onClick?.(e);
        context.setOpen(true);
      }}
    >
      {children}
    </button>
  );
};

interface DialogContentProps extends React.HTMLAttributes<HTMLDivElement> {}

const DialogContent = ({ children, className, ...props }: DialogContentProps) => {
  const context = React.useContext(DialogContext);
  if (!context) {
    throw new Error('DialogContent must be used within a Dialog');
  }

  return (
    <div
      className={`fixed inset-0 z-50 flex items-center justify-center p-4 ${className || ''}`}
      {...props}
    >
      <div className="fixed inset-0 bg-black/50" onClick={() => context.setOpen(false)} />
      <div className="relative bg-white dark:bg-gray-800 rounded-lg shadow-xl p-6 w-full max-w-md">
        {children}
      </div>
    </div>
  );
};

interface DialogHeaderProps extends React.HTMLAttributes<HTMLDivElement> {}

const DialogHeader = ({ className, ...props }: DialogHeaderProps) => (
  <div className={`flex flex-col space-y-2 text-center sm:text-left ${className || ''}`} {...props} />
);

interface DialogTitleProps extends React.HTMLAttributes<HTMLHeadingElement> {}

const DialogTitle = ({ className, ...props }: DialogTitleProps) => (
  <h3 className={`text-lg font-semibold leading-none tracking-tight ${className || ''}`} {...props} />
);

interface DialogDescriptionProps extends React.HTMLAttributes<HTMLParagraphElement> {}

const DialogDescription = ({ className, ...props }: DialogDescriptionProps) => (
  <p className={`text-sm text-muted-foreground ${className || ''}`} {...props} />
);

interface DialogFooterProps extends React.HTMLAttributes<HTMLDivElement> {}

const DialogFooter = ({ className, ...props }: DialogFooterProps) => (
  <div className={`flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2 ${className || ''}`} {...props} />
);

export {
  Dialog,
  DialogTrigger,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter,
};