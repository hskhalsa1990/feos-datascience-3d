// UNTESTED here (no solc). Solidity has no file I/O, so data is stored on-chain.
// Values are scaled by 1000 (integers). Deploy, call addRecord for each row, then stats().
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract PcsaftStats {
    struct Record { uint256 molarweight; uint256 epsilonK; bool assoc; }
    Record[] public records;

    function addRecord(uint256 molarweightX1000, uint256 epsilonKX1000, bool hasAssoc) external {
        records.push(Record(molarweightX1000, epsilonKX1000, hasAssoc));
    }

    /// returns (n, mean molarweight x1000, mean epsilon_k x1000, association fraction x1000)
    function stats() external view returns (uint256 n, uint256 meanMw, uint256 meanEps, uint256 assocFrac) {
        n = records.length;
        require(n > 0, "no data");
        uint256 mw; uint256 eps; uint256 a;
        for (uint256 i = 0; i < n; i++) {
            mw += records[i].molarweight;
            eps += records[i].epsilonK;
            if (records[i].assoc) a++;
        }
        return (n, mw / n, eps / n, (a * 1000) / n);
    }
}
