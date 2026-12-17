package fixtures.warehouse;

import java.rmi.Remote;
import java.rmi.RemoteException;
import java.util.Map;

public interface StockLevelService extends Remote {

    // Arbitrary object graphs are unmarshalled before the call is dispatched.
    // ruleid: vygl.java.rmi.remote-interface-object-param-deserialization
    void recordDelivery(Object deliveryNote) throws RemoteException;

    // ruleid: vygl.java.rmi.remote-interface-object-param-deserialization
    int adjustLevels(long warehouseId, Map<String, Integer> deltas) throws RemoteException;

    // Primitive arguments are read straight off the wire, no deserialisation gadget possible.
    // ok: vygl.java.rmi.remote-interface-object-param-deserialization
    int unitsInStock(long articleNumber) throws RemoteException;

    // ok: vygl.java.rmi.remote-interface-object-param-deserialization
    boolean reserve(long articleNumber, int quantity, boolean partialAllowed) throws RemoteException;

    // ok: vygl.java.rmi.remote-interface-object-param-deserialization
    double fillRatio() throws RemoteException;
}

// A local callback contract that is never exported over RMI.
interface StockChangeListener {

    // ok: vygl.java.rmi.remote-interface-object-param-deserialization
    void levelChanged(Object changeEvent) throws IllegalStateException;
}
